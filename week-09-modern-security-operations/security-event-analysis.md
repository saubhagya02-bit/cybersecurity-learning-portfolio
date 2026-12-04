# Investigation B — Security Event Analysis

## Objective

Examine real log data from my own Ubuntu virtual machine, identify the fields each log entry contains, and distinguish ordinary system activity from entries that deserve further investigation.

The goal is to explain clearly what the evidence **does and does not establish**, without inventing a security incident or assuming that an unusual entry proves compromise.

## Environment

- **Operating system:** Ubuntu Linux (GNOME desktop)
- **Virtualisation platform:** Oracle VirtualBox
- **Log sources:** systemd journal (`journalctl`), `/var/log/syslog`, `/var/log/auth.log`, and a directory listing of `/var/log`
- **Investigation date:** 3 December 2026
- **Time zone:** UTC+05:30 (inferred from the comparison between a Unix timestamp and the local time displayed in the NetworkManager log entry)

The NetworkManager entry with Unix timestamp `1796303458` converts to approximately 13:10:58 UTC, corresponding to 18:40:58 at UTC+05:30. This time-zone interpretation is an inference rather than an explicit log field.

### Commands used

```bash
journalctl -n 50 --no-pager
ls -lah /var/log
sudo tail -n 50 /var/log/syslog
sudo tail -n 30 /var/log/auth.log
```

The optional SSH journal check (`sudo journalctl -u ssh`) was not included in the evidence because the SSH service was not available in the VM.

The `/var/log/auth.log` file was available and was used as the authentication-related log source.

## Log Fields Observed

The sampled journal, syslog, and authentication entries contain several common fields. However, the exact format and available fields vary depending on the log source and event.

Example of a sanitised authentication log entry:

```text
Dec  3 18:40:17 <vm-hostname> sudo:   <user> : TTY=pts/0 ; PWD=/home/<user> ; USER=root ; COMMAND=/usr/bin/apt install systemd
```

| Field | Example from my logs | Meaning |
|---|---|---|
| Timestamp | `Dec 3 18:40:17` | When the event occurred. The displayed entry does not include the year or time zone. |
| Hostname | `<vm-hostname>` | Identifies the machine that generated the event. |
| Process / service | `sudo[3683]`, `PackageKit[1162]`, `anacron[664]` | Identifies the process or service that generated the entry. The number in brackets is its process ID. |
| User | `<user>`, `USER=root`, `uid=1000` | Identifies the account associated with the activity and, where applicable, the account under which the command ran. |
| Event message | `COMMAND=/usr/bin/apt install systemd` | Describes the recorded action or event. |
| Result | `session opened`, `session closed`, `obtained auth`, `finished with success`, `failed`, `timed out` | Provides information about the outcome of an operation, when available. |

Other useful details:

- `TTY=pts/0` indicates that the command originated from an interactive terminal.
- `uid=1000` identifies the normal user account in this VM.
- `uid=0` identifies the root account.

## Normal Activity

The following entries were identified as ordinary activity based on the available log evidence and the actions performed during the investigation.

| # | Observation | Source | Timestamp | Why it appears ordinary | Additional evidence that would confirm it |
|---|---|---|---|---|---|
| N1 | `sudo` runs `snap install journal`, `apt update`, and `apt install systemd`, each followed by a root session opening and closing. | `auth.log` | 18:39:25, 18:39:59, 18:40:17 | These commands were run from `pts/0` by my own account (`uid=1000`) while working in the terminal. The recorded sessions close within seconds. | Shell history and `/var/log/apt/history.log` could help confirm the commands and their results. |
| N2 | `sudo tail -n 50 /var/log/syslog` and `sudo tail -n 30 /var/log/auth.log` were executed. | `auth.log` | 18:49:08, 18:49:24 | These are the log-inspection commands used during the investigation. Reading logs creates additional authentication log entries. | The commands correspond to the actions performed during the investigation. |
| N3 | `pkexec` runs `update-notifier` with `package-system-locked`, followed by PackageKit reporting that a transaction finished successfully. | `auth.log`, journal | 18:40:23–18:40:25 | This is consistent with Ubuntu's update-notifier checking package-manager activity after an `apt` operation. | Confirming the package ownership of the relevant executable could provide additional evidence. |
| N4 | AptDaemon starts, queues, and simulates a transaction after `update-manager` activates `org.debian.apt` through D-Bus. | Journal | 18:40:33–18:40:34 | This is consistent with package-management and update-manager activity. | `/var/log/apt/history.log` could provide more information about package transactions. |
| N5 | `anacron` starts and finishes `cron.daily`, and the timestamp is updated to 2026-12-03. | Journal | 18:40:56–18:40:57 | This is consistent with scheduled daily maintenance activity. | `/etc/cron.daily/` and `/etc/anacrontab` could confirm the scheduled jobs. |
| N6 | NetworkManager records a DHCP lease on `enp0s8` with a `192.168.56.x` address. Later, it records `CONNECTED_SITE` and the dispatcher service starts and stops. | Journal, `syslog` | 18:40:58, 18:43:40–18:43:51 | Network configuration changes are expected during VM startup and network connection activity. The address belongs to a private IP range commonly used in VirtualBox host-only networking. | `ip addr` and the VirtualBox network adapter settings could confirm the network configuration. |
| N7 | `esm-cache`, `apt-news`, `whoopsie`, and `update-notifier-download` services start and later show `Deactivated successfully`. | Journal | 18:39:59–18:40:57 | These entries are consistent with short-lived Ubuntu maintenance services completing their tasks. | `systemctl list-timers` could help identify scheduled activities. |
| N8 | D-Bus activates `Tracker3.Miner.Extract`, `org.gnome.Nautilus`, `hostname1`, and `DiskUtility`. | `syslog` | 18:43:54–18:44:46 | These entries are consistent with GNOME desktop components and services being activated on demand. | The desktop activity performed at the time could provide additional context. |
| N9 | The GDM greeter session closes and a user session is registered with polkit. | `auth.log` | 18:36:17–18:36:24 | This is consistent with the transition from the login screen to my desktop session. | `last` and `wtmp` could provide additional login-session information. |

## Unusual Activity

The following entries were marked for closer attention because they contain errors, repeated events, warnings, or activity that cannot be fully explained using the available screenshots.

| # | Observation | Source | Timestamp | Why it looks unusual | Possible explanation | Additional evidence that would help |
|---|---|---|---|---|---|---|
| U1 | PackageKit records repeated attempts to obtain authorisation for `...system-sources-refresh`, followed by successful authorisation. | `auth.log` | 18:36:41, 18:38:00, 18:38:04, 18:38:07 | Repeated privilege-related requests occur within a short period. | These may be related to software-source refresh requests from Ubuntu's update tools. The successful authorisations are associated with my own `uid=1000`. | Check whether Software & Updates or another update tool was opened at those times. PackageKit and polkit logs could provide more context. |
| U2 | `dbus-daemon` reports: `Failed to activate service 'org.bluez': timed out (service_start_timeout=25000ms)`. | `auth.log` | 18:36:57 | A service activation attempt timed out. | A possible explanation is that the VM does not have Bluetooth hardware available, causing the Bluetooth service request to time out. | `systemctl status bluetooth`, `lsusb`, and `rfkill list` could provide additional information. |
| U3 | An `update-notifier` Python traceback reports a type-conversion error involving `dbus.Double` and `gint` in `aptdaemon/client.py`. | `syslog` | 18:42:46 | A traceback indicates that an application encountered an error. | This may be a software compatibility or type-conversion issue in the update-notifier/aptdaemon process. The available log entry does not establish the exact root cause. | Further investigation of the installed package versions, related logs, and relevant Ubuntu bug reports would help identify the cause. |
| U4 | `gnome-shell` records assertion warnings, including `G_IS_OBJECT` and window-manager timestamp-related messages. | Journal, `syslog` | 18:40:27, 18:43:54, 18:44:00, 18:44:45 | Assertion failures and warnings indicate that a desktop component encountered unexpected conditions. | These may be related to ordinary desktop application behaviour or graphical software issues. They do not independently indicate intrusion. | Check whether the warnings repeat when particular desktop applications are opened. |
| U5 | `update-notifier.desktop` entries are displayed as `[90B blob data]`, `[163B blob data]`, and `[101B blob data]`. | Journal | 18:40:25 | The contents are not displayed as ordinary readable text. | The journal may be displaying non-text or binary payloads as blob data. This does not establish that the content is malicious. | `journalctl -o verbose` or `journalctl -a` could provide additional information about the entries. |
| U6 | `PyGIWarning` reports that `PackageKitGlib` was imported without specifying a version, and another warning states that an additional step is required to open the cache. | Journal | 18:40:33–18:40:34 | These messages indicate warnings during package-management activity. | They may be related to application configuration or package-management behaviour. The messages alone do not indicate an authentication failure or security incident. | `/var/log/apt/term.log` and `/var/log/apt/history.log` could provide more transaction context. |
| U7 | `/var/log` contains `nginx` and `openvpn` directories, although I do not remember currently using those services. | `/var/log` listing | Directories dated 2 Oct 2025 (`nginx`) and 22 Aug 2022 (`openvpn`) | These directories are associated with web-server and VPN software, so their presence deserves verification. | They may be leftovers from earlier software installations or experiments. Their presence does not prove that the services are currently running. | Check installed packages, running services, and listening sockets to establish whether the software is currently active. |

## Evidence Interpretation

The following table maps the example categories in the investigation guide to the actual observations.

| Example category | What my logs show | Interpretation | What additional evidence would be useful? |
|---|---|---|---|
| Normal user login | The GDM session closes and my user session is registered with polkit (N9). | Consistent with normal login activity during my own VM session. | Check `last` to compare the login time and account. |
| Failed login | No `authentication failure`, `Failed password`, or incorrect `sudo` password entries were observed in the captured 30-line `auth.log` excerpt. The `btmp` file was reported as 0 bytes. | No failed login activity was identified in the available captured evidence. This does not prove that no failed attempts occurred outside the examined period. | Examine the complete authentication logs, rotated files, and `sudo lastb` output where available. |
| Service started | NetworkManager dispatcher, Tracker miner, hostname service, and AptDaemon appear in the logs (N4, N6, N8). | These entries are consistent with ordinary system and desktop service activity. | Confirm whether the services are expected and enabled on this VM. |
| Unexpected privilege change | Root actions are recorded through `sudo` or `pkexec` and are associated with my own account and the commands I ran (N1–N3, U1). | The observed privilege-related activity is consistent with my own administrative actions. | Compare authentication logs with shell history and package-management logs. |

Overall, the entries examined can be explained by my own activity, routine Ubuntu desktop services, or software warnings and errors. The timeline is consistent with VM startup and login at approximately 18:35–18:36, package-management activity at 18:39–18:40, maintenance activity around 18:40, and log inspection at approximately 18:49.

## Alternative Explanations

Several entries could initially appear suspicious but have possible ordinary explanations.

- **Repeated PackageKit authorisations (U1):** These could be interpreted as repeated attempts to obtain elevated privileges. An alternative explanation is that Ubuntu's update tools requested authorisation during software-source refresh activity. The entries are associated with my own user ID, but the exact initiating application should be confirmed.
- **Bluetooth timeout (U2):** This could indicate a failed service activation. One possible explanation is that the VM does not have Bluetooth hardware available.
- **Python traceback (U3):** This could initially appear to indicate application tampering. However, it may be a software compatibility or type-conversion issue. The exact root cause requires further investigation.
- **`nginx` and `openvpn` directories (U7):** These could suggest that web-server or VPN software was installed previously. However, the directories alone do not establish that either service is currently running.
- **No failed login entries:** This could mean that no failed login attempts occurred during the examined period. However, older events may exist in rotated logs, and the absence of an SSH service limits the assessment of remote-login activity.
- **Empty `dpkg.log`:** An empty file does not establish that no package activity occurred. The package-management history and terminal logs would be needed to confirm the result of the commands.

These examples demonstrate why log entries should be interpreted in context instead of being labelled malicious based on a single warning or error.

## Additional Evidence Required

The following sources and checks could provide a more complete understanding of the observed activity:

- **Full authentication history:** Examine `auth.log` and rotated copies such as `auth.log.1` and compressed older logs to identify additional authentication events.
- **Login records:** Use `last`, `who`, and `sudo lastb` where available to review successful and failed login records.
- **Package-management history:** Inspect `/var/log/apt/history.log` and `/var/log/apt/term.log` to understand package operations.
- **Command history:** Review shell history to compare the recorded `sudo` commands with the actions performed during the investigation.
- **Running services:** Use `systemctl list-units --type=service --state=running` to identify active services, including nginx and OpenVPN if installed.
- **Listening network sockets:** Use `ss -tulpn` to review locally listening services and their associated processes.
- **Journal details:** Use `journalctl -o verbose` to inspect detailed journal fields and investigate entries displayed as blob data.
- **Warnings and errors:** Use `journalctl -p warning -b` to examine warning-level and error-level events from the current boot.
- **System information:** Use `lsb_release -d` and `timedatectl` to record the Ubuntu release and configured time zone.
- **Network configuration:** Review the VirtualBox adapter settings and `ip addr` output to understand the network configuration associated with `enp0s8`.

These checks are suggested follow-up investigations. They should not be described as completed unless the commands are actually executed and their results examined.

## Limitations

This investigation has several limitations:

- The screenshots contain only the most recent 30–50 lines from each source and a partial `/var/log` directory listing. Therefore, the examined evidence covers approximately 18:36–18:49 on a single day rather than the complete system history.
- The traditional syslog and authentication entries do not explicitly display the time zone or year. The UTC+05:30 interpretation is inferred from a Unix timestamp in a NetworkManager entry.
- The investigation was conducted on a single Ubuntu VM used for coursework. NetworkManager recorded DHCP and network-connection activity, but I did not conduct a separate investigation of application-level network traffic.
- `auth.log` records that a command was launched, but it does not necessarily prove that the command completed successfully. Other log sources are needed to establish the outcome.
- Logs can be modified or deleted by privileged users. Therefore, the absence of suspicious entries does not prove that no security issue occurred.
- The SSH journal was not examined because the SSH service was not available in the VM. Consequently, remote-login activity was not assessed directly through SSH service logs.
- Hostname and username information was redacted for publication, which reduces some of the context available to readers.
- The investigation represents a limited sample of normal activity on this VM. Its findings should not be generalised to other systems or organisations.

## Conclusion

The reviewed log entries show activity consistent with ordinary use of my Ubuntu VM. Examples include package management through `sudo`, Ubuntu update and maintenance services, desktop components being activated on demand, NetworkManager activity, and the commands used to inspect the logs.

Several entries were selected for closer attention, including repeated PackageKit authorisations, a Bluetooth service timeout, a Python traceback, GNOME assertion warnings, journal blob entries, and the presence of nginx and OpenVPN log directories. These entries have possible benign explanations, but some would require additional evidence to confirm their exact causes.

No failed login entries or unexpected privilege changes were identified in the captured evidence.

However, this investigation **does not prove that the system is secure or uncompromised**. It supports the narrower conclusion that, within the limited log entries examined from approximately 18:36 to 18:49, I did not identify activity that independently establishes a security incident.

The investigation demonstrated the importance of examining timestamps, users, processes, event messages, and outcomes together. It also showed that unusual events should be investigated with additional evidence before conclusions are made.



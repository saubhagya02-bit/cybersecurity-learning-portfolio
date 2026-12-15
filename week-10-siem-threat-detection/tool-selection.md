# Week 10 — Monitoring Tool Selection

## Objective

Compare two free approaches for security monitoring and select a suitable environment for practical SIEM-related event analysis.

## Approaches considered

### Approach 1 — Wazuh

Wazuh is an open-source security monitoring platform that provides centralised event collection, security analysis and alerting.

**Advantages:**
- Centralised security monitoring.
- Supports multiple log sources.
- Provides security alerts and dashboards.
- Offers endpoint monitoring capabilities.

**Limitations:**
- Requires more system resources.
- Installation and configuration are more complex.
- May be unsuitable for a VM with limited memory and storage.

### Approach 2 — Local log analysis

Local log analysis uses Ubuntu log files, CSV datasets and Python scripts to inspect events and identify suspicious patterns.

**Advantages:**
- Free to use.
- Requires fewer system resources.
- Easy to configure.
- Supports filtering, searching and event counting.
- Allows custom detection logic using Python.

**Limitations:**
- Does not provide all the capabilities of a full SIEM.
- Detection rules must be developed manually.
- Does not automatically collect events from multiple systems.

## Comparison

| Criteria | Wazuh | Local log analysis |
|---|---|---|
| Cost | Free, open-source | Free |
| Hardware requirements | Higher | Low |
| Data sources | Multiple supported sources | Local logs and datasets |
| Event searching | SIEM interface | Terminal and Python |
| Detection rules | Supported | Manually developed |
| Correlation | Built-in capabilities | Manually implemented |
| Setup complexity | Higher | Low |

## Selected approach

I selected local log analysis using Ubuntu, CSV event datasets and Python.

My Ubuntu virtual machine has approximately 1.9 GiB of RAM and 6.8 GB of available disk space. Therefore, installing and operating a full SIEM platform may place unnecessary resource pressure on the virtual machine.

Local log analysis provides a practical way to study event searching, filtering, aggregation, detection hypotheses and detection evaluation within the available resources.

## Planned practical activities

The selected environment will be used to:

- Import and inspect synthetic security events.
- Search and filter authentication events.
- Identify repeated unsuccessful web requests.
- Review privilege-change events.
- Develop three detection use cases.
- Test normal, suspicious and boundary cases.
- Refine one detection based on observed results.

## Limitations

This environment is a lightweight local log-analysis workflow, not a complete SIEM deployment. It does not provide the same centralised collection, dashboards, integrations and automated monitoring capabilities as Wazuh.

The results will be limited to the supplied dataset and the detection logic developed for this investigation.

## Conclusion

Local log analysis was selected because it is free, lightweight and appropriate for the available virtual-machine resources. It provides a suitable environment for demonstrating the core event-analysis and detection-evaluation concepts required for Week 10.

## References

- Wazuh Documentation: https://documentation.wazuh.com/
- Python Documentation: https://docs.python.org/3/

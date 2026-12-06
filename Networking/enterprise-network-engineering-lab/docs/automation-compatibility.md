# Platform support matrix

| Capability | Typical IOL L2/L3 | Recommended approach |
|---|---|---|
| CLI over SSH | Usually available when configured | Paramiko / Netmiko / Ansible network_cli |
| YAML | Local automation host | Inventory + data modeling; independent of router support |
| Jinja2 | Local automation host | Offline render + review before deployment |
| Python | Local automation host | Netmiko / parsing / testing |
| NETCONF/RESTCONF | Do **not** assume supported | Check IOS image features; use IOS XE / CSR1000v / Catalyst 8000v / sandbox when necessary |
| gNMI/telemetry | Do **not** assume supported | Modern supported platform / telemetry exporter |
| FortiGate REST API | FortiOS version/licensing-dependent | Test API accounts and permissions in isolated lab |
| L2 snooping/DAI/PAgP | Image-dependent | Check CLI help and verify features before planning graded tests |

Verify every advanced protocol on your *actual* image with `show version`, feature-specific `?`, and a small isolated test. Avoid using the wrong IOS XE syntax on IOL.

# Ansible upgrade path

Once SSH/Netmiko succeeds, install `ansible-core` plus `cisco.ios` collection, then use `ansible.netcommon.network_cli` and `cisco.ios.ios_command` with an inventory populated from your validated host list. Secrets should come from environment variables or Ansible Vault, never from committed YAML. Ansible connection/version compatibility is image dependent.

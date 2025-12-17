# wit.mount

Variable-driven SMB/CIFS mount management role for Ansible.

## Overview

This role provides a flexible, variable-driven approach to managing SMB/CIFS mounts. It handles server reachability checks, mountpoint creation, fstab management, and mount operations for multiple shares defined in variables.

## Features

- **Variable-driven configuration** - Define all shares in host variables
- **Server reachability checks** - Only attempts mounts when SMB server is available
- **Automatic mountpoint creation** - Creates mount directories as needed
- **fstab management** - Optional fstab entry management
- **Flexible UID/GID mapping** - Per-share user/group ownership
- **Configurable permissions** - Custom file and directory modes
- **SMB version control** - Configurable SMB protocol version

## Requirements

- Ansible >= 2.15
- `cifs-utils` package (automatically installed)
- SMB/CIFS server access

## Variables

### Main Variables

| Variable | Type | Default | Description |
|----------|------|---------|-------------|
| `smb_shares` | list | `[]` | List of SMB share configurations |

### SMB Share Configuration

Each item in `smb_shares` supports these fields:

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `server_host` | string | yes | - | SMB server hostname/IP |
| `share_path` | string | yes | - | Full SMB share path (e.g., `//server/share`) |
| `mount_point` | string | yes | - | Local mount directory |
| `username` | string | yes | - | SMB username |
| `password` | string | no | `vault_jellyfin_cifs_password` | SMB password |
| `uid` | string | yes | - | Mount owner UID |
| `gid` | string | yes | - | Mount owner GID |
| `server_port` | string | no | `445` | SMB server port |
| `server_timeout` | string | no | `3` | Server reachability timeout (seconds) |
| `smb_version` | string | no | `3.1.1` | SMB protocol version |
| `file_mode` | string | no | `0755` | File permissions |
| `dir_mode` | string | no | `0755` | Directory permissions |
| `mount_dir_mode` | string | no | `0755` | Mount directory permissions |
| `fstab_options` | string | no | `""` | Additional fstab options |
| `manage_fstab` | boolean | no | `true` | Whether to manage fstab entries |

## Usage

### 1. Define SMB Shares in Host Variables

```yaml
# host_vars/hostname.example.com/vars.yml
smb_shares:
  - server_host: "files.example.com"
    share_path: "//files.example.com/documents"
    mount_point: "/mnt/documents"
    username: "docuser"
    password: "{{ vault_docs_password }}"
    uid: "0"
    gid: "0"
    smb_version: "3.0"
```

### 2. Include Role in Playbook

```yaml
# playbook.yml
- hosts: file_servers
  roles:
    - wit.mount
```

### 3. Run Playbook

```bash
ansible-playbook playbook.yml
```

## Examples

### TrueNAS SMB Share

```yaml
smb_shares:
  - server_host: "truenas.local"
    share_path: "//truenas.local/share"
    mount_point: "/mnt/share"
    username: "share"
    uid: "1000"
    gid: "1000"
    file_mode: "0755"
    dir_mode: "0755"
```


## Security Considerations

- Store SMB passwords in Ansible Vault
- Use dedicated service accounts with minimal permissions
- Consider using `uid_map` and `gid_map` for complex permission scenarios
- Regularly rotate SMB credentials

## Troubleshooting

### Common Issues

1. **Mount fails with permission denied**
   - Verify SMB credentials
   - Check share permissions on server
   - Ensure UID/GID exists on client

2. **Stale file handles**
   - Role automatically handles unmount/remount
   - SMB is more reliable than NFS for this issue

3. **Server unreachable**
   - Role checks server availability before mounting
   - Check network connectivity and firewall rules

### Debug Mode

Enable detailed logging:

```bash
ansible-playbook playbook.yml -vvv
```

## Dependencies

- `cifs-utils` package (automatically installed)
- Network connectivity to SMB servers
- Appropriate SMB server permissions

## License

MIT License - see LICENSE file for details.

## Author

Manfred Wisniewski IT Solutions

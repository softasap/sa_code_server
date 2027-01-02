sa_code_server
==============

[![Build Status](https://github.com/softasap/sa_code_server/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa_code_server/actions?query=workflow%3ACI)

Role installs [code-server](https://github.com/coder/code-server) — VS Code
running in the browser, managed as a systemd service — on a development
server (usually vagrant). The role deploys the official standalone release
tarball (bundles its own node runtime, no distro node/npm needed), wires a
systemd unit running as the playbook user, and serves the web UI with
password auth.

Release tracking
----------------

The role pins a specific upstream release and verifies its sha256 before
unpacking:

- `code_server_version` — pinned release, default `4.151.0`
  (migrated from the abandoned 2019-era `cdr/code-server` `2.1692-vsc1.39.2`
  line; code-server lives at `coder/code-server`, releases 4.x).
- `code_server_sha256_amd64` / `code_server_sha256_arm64` — sha256 of the
  standalone release tarballs. When you override the version, override the
  matching checksums too (the download task refuses mismatched artifacts).

Supported platforms: glibc Linux (Debian/Ubuntu and RedHat families),
amd64 and arm64. Alpine/musl is NOT supported by upstream standalone
releases (no musl build is published; upstream routes Alpine users through
an npm-from-source install) — the role fails fast on the Alpine family.

Role variables
--------------

```YAML
code_server_version: "4.151.0"
code_server_sha256_amd64: "91df6a8166151ff511b353a9e6b55eb07ac510c72f22d1ec2b6283e97a3bdd1a"
code_server_sha256_arm64: "c63a93feaf4f902ca3af7a0ce784777d0a0abbcfcf29376a722406696b75b4ef"
code_server_install_dir: /opt/code_server
# user-relative, root-safe: resolves to /root/... when code_server_user is root
code_server_data_dir: "{{ ('/root' if code_server_user == 'root' else '/home/' ~ code_server_user) }}/.local/share/code-server"
code_server_work_dir: "{{ ('/root' if code_server_user == 'root' else '/home/' ~ code_server_user) }}/"
code_server_password: "change-me"   # legacy default was "q" — override it
code_server_user: "{{ ansible_user_id }}"
code_server_host: 0.0.0.0
code_server_port: 8880
```

The service

- runs as `code_server_user` (the user the playbook connects as),
- listens on `code_server_host:code_server_port` with `--auth password`,
- reads the password from the environment file
  `{{ code_server_install_dir }}/env` (mode 0600, every password-touching
  task is no_log'ed),
- opens `code_server_work_dir` in the editor,
- is enabled and started via `/etc/systemd/system/code-server.service`,
  restarted automatically when the unit or env file changes.

After provisioning, point your browser at
`http://<server>:{{ code_server_port }}` and log in with
`code_server_password`.

Example of usage:

Simple

```YAML

     - {
         role: "sa_code_server"
       }


```

Advanced

```YAML
roles:
    -  {
         role: "sa_code_server",
         code_server_password: "my-secret-pass",
         code_server_port: 8880
       }


```



Usage with ansible galaxy workflow
----------------------------------

If you installed the `sa_code_server` role using the command


`
   ansible-galaxy install softasap.sa_code_server
`

the role will be available in the configured folder
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa_code_server"
       }

```


Standalone box example
----------------------

`box-example/` provisions a real box outside molecule: run
`./init_galaxy.sh` once (pulls the role from galaxy per
`requirements.yml`), then `REMOTE_HOST=<box-ip> ./provision_box.sh`
(env-driven; see the script header for the variables).

Testing
-------

- `make molecule-libvirt` — full molecule run over the libvirt matrix
  (ubuntu2404, debian13, rocky9).
- `make molecule-docker` — docker scenario (ubuntu2404 + ubuntu2604
  containers running real systemd, safe cgroup-v2 recipe).
- The molecule verify executes the service end-to-end: installed version
  equals the pin, service active+enabled, the login page answers on the
  configured port, an authenticated session round-trip serves the
  workbench UI, and the marker is re-observed after a service restart.
  A full browser session is out of scope for lab proof — the HTTP
  marker + version + restart round-trip is the acceptance bar.



Copyright and license
---------------------

Code is dual licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) and the [MIT License] (http://opensource.org/licenses/MIT). Choose the one that suits you best.

Reach us:

Subscribe for roles update at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)

Discover other roles at  http://www.softasap.com/roles/registry_generated.html

visit our blog at http://www.softasap.com/blog/archive.html

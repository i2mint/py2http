# py2http.logs

Debug logging for py2http, as a separate concern controlled from outside the code (#1).

Everything py2http says about what it is doing goes through the `py2http` logger namespace
(`py2http.service`, …), never `print`. Python’s own defaults make it silent: nothing below
`WARNING` is emitted unless the application configures logging, and warnings and errors surface on
stderr as for any library. Two ways to turn the rest on, with no edit to py2http or the served app:

- from code: `py2http.logs.enable_debug()` (undo with [`disable_debug()`](#py2http.logs.disable_debug)), or the application’s own
  `logging.getLogger("py2http").setLevel(...)` and handlers;
- from the environment: `PY2HTTP_DEBUG=1` (or a level name such as `INFO`), read when py2http is
  imported.

```pycon
>>> import logging
>>> enable_debug(handler=logging.NullHandler())
>>> logging.getLogger("py2http").level == logging.DEBUG
True
>>> disable_debug()
>>> logging.getLogger("py2http").level == logging.NOTSET
True
>>> _level_from_env("1"), _level_from_env("info"), _level_from_env("nonsense"), _level_from_env("")
(10, 20, None, None)
```

### Module Attributes

| [`DEBUG_ENV`](#py2http.logs.DEBUG_ENV)   | `1`/`true`/`yes` or a level name.   |
|--------------------------------------------------------------|-------------------------------------|

### Functions

| [`disable_debug`](#py2http.logs.disable_debug)()                  | Undo [`enable_debug()`](#py2http.logs.enable_debug): remove its handler and put the logger's level back to inherited.   |
|-----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| [`enable_debug`](#py2http.logs.enable_debug)([level, handler])   | Turn py2http's logging on at `level`, writing to `handler` (default: a stderr stream handler).                                           |
| [`enable_debug_from_env`](#py2http.logs.enable_debug_from_env)([environ]) | Switch debug logging on when `PY2HTTP_DEBUG` asks for it; whether it did.                                                                |
| [`get_logger`](#py2http.logs.get_logger)([suffix])             | The `py2http` logger, or its child `py2http.<suffix>`.                                                                                   |

### py2http.logs.DEBUG_ENV *= 'PY2HTTP_DEBUG'*

`1`/`true`/`yes` or a level name.

* **Type:**
  Environment variable that switches debug logging on at import

### py2http.logs.disable_debug()

Undo [`enable_debug()`](#py2http.logs.enable_debug): remove its handler and put the logger’s level back to inherited.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### py2http.logs.enable_debug(level=10, `*`, handler=None)

Turn py2http’s logging on at `level`, writing to `handler` (default: a stderr stream handler).

Idempotent: calling it again replaces the handler it installed before.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### py2http.logs.enable_debug_from_env(environ=environ({'SHELL': '/bin/bash', 'SELENIUM_JAR_PATH': '/usr/share/java/selenium-server.jar', 'GITHUB_WORKSPACE': '/home/runner/work/py2http/py2http', 'JAVA_HOME_11_X64': '/usr/lib/jvm/temurin-11-jdk-amd64', 'JAVA_HOME_25_X64': '/usr/lib/jvm/temurin-25-jdk-amd64', 'PROJECT_NAME': 'py2http', 'PKG_CONFIG_PATH': '/opt/hostedtoolcache/Python/3.12.16/x64/lib/pkgconfig', 'GITHUB_PATH': '/home/runner/work/_temp/_runner_file_commands/add_path_7567cb5d-b6e7-4e70-9399-75e9fca8c563', 'GITHUB_ACTION': '_\_i2mint_epythet', 'JAVA_HOME': '/usr/lib/jvm/temurin-25-jdk-amd64', 'GITHUB_RUN_NUMBER': '254', 'RUNNER_NAME': 'GitHub Actions 1000038868', 'GRADLE_HOME': '/usr/share/gradle-9.9.3', 'GITHUB_REPOSITORY_OWNER_ID': '47563785', 'ACTIONS_RUNNER_ACTION_ARCHIVE_CACHE': '/opt/actionarchivecache', 'XDG_CONFIG_HOME': '/home/runner/.config', 'Python_ROOT_DIR': '/opt/hostedtoolcache/Python/3.12.16/x64', 'MEMORY_PRESSURE_WRITE': 'c29tZSAyMDAwMDAgMjAwMDAwMAA=', 'DOTNET_SKIP_FIRST_TIME_EXPERIENCE': '1', 'ANT_HOME': '/usr/share/ant', 'GITHUB_TRIGGERING_ACTOR': 'thorwhalen', 'pythonLocation': '/opt/hostedtoolcache/Python/3.12.16/x64', 'GITHUB_REF_TYPE': 'branch', 'HOMEBREW_CLEANUP_PERIODIC_FULL_DAYS': '3650', 'ACTIONS_RUNNER_RETURN_JOB_RESULT_FOR_HOSTED': '1', 'ANDROID_NDK': '/usr/local/lib/android/sdk/ndk/27.3.13750724', 'BOOTSTRAP_HASKELL_NONINTERACTIVE': '1', 'PWD': '/home/runner/work/py2http/py2http', 'PIPX_BIN_DIR': '/opt/pipx_bin', 'LOGNAME': 'runner', 'GITHUB_ARTIFACTS_LIST': '/home/runner/work/_temp/_runner_file_commands/artifacts_list_7567cb5d-b6e7-4e70-9399-75e9fca8c563', 'GITHUB_REPOSITORY_ID': '270721702', 'GITHUB_ACTIONS': 'true', 'USE_BAZEL_FALLBACK_VERSION': 'silent:', 'ANDROID_NDK_LATEST_HOME': '/usr/local/lib/android/sdk/ndk/30.0.16248370', 'SYSTEMD_EXEC_PID': '1784', 'GITHUB_SHA': '848ce2375454f175ac69be2604ae03b494d6c645', 'GITHUB_WORKFLOW_REF': 'i2mint/py2http/.github/workflows/ci.yml@refs/heads/master', 'POWERSHELL_DISTRIBUTION_CHANNEL': 'GitHub-Actions-Linux', 'RUNNER_ENVIRONMENT': 'github-hosted', 'DOTNET_MULTILEVEL_LOOKUP': '0', 'GOROOT_1_27_X64': '/opt/hostedtoolcache/go/1.27.4/x64', 'GITHUB_REF': 'refs/heads/master', 'RUNNER_OS': 'Linux', 'GITHUB_REF_PROTECTED': 'false', 'HOME': '/home/runner', 'GITHUB_API_URL': 'https://api.github.com', 'LANG': 'C.UTF-8', 'GOROOT_1_25_X64': '/opt/hostedtoolcache/go/1.25.14/x64', 'RUNNER_TRACKING_ID': 'github_b0b2a632-a7d6-47c3-b9b1-3def09fd91a5', 'RUNNER_ARCH': 'X64', 'MEMORY_PRESSURE_WATCH': '/sys/fs/cgroup/system.slice/hosted-compute-agent.service/memory.pressure', 'RUNNER_TEMP': '/home/runner/work/_temp', 'GITHUB_STATE': '/home/runner/work/_temp/_runner_file_commands/save_state_7567cb5d-b6e7-4e70-9399-75e9fca8c563', 'EDGEWEBDRIVER': '/usr/local/share/edge_driver', 'JAVA_HOME_21_X64': '/usr/lib/jvm/temurin-21-jdk-amd64', 'GITHUB_ENV': '/home/runner/work/_temp/_runner_file_commands/set_env_7567cb5d-b6e7-4e70-9399-75e9fca8c563', 'GITHUB_EVENT_PATH': '/home/runner/work/_temp/_github_workflow/event.json', 'INVOCATION_ID': 'dae5a0fdfa774244a1079a7d959b25e0', 'GITHUB_EVENT_NAME': 'push', 'GITHUB_RUN_ID': '50321026399', 'JAVA_HOME_17_X64': '/usr/lib/jvm/temurin-17-jdk-amd64', 'ANDROID_NDK_HOME': '/usr/local/lib/android/sdk/ndk/27.3.13750724', 'GITHUB_STEP_SUMMARY': '/home/runner/work/_temp/_runner_file_commands/step_summary_7567cb5d-b6e7-4e70-9399-75e9fca8c563', 'HOMEBREW_NO_AUTO_UPDATE': '1', 'GITHUB_ACTOR': 'thorwhalen', 'NVM_DIR': '/home/runner/.nvm', 'SGX_AESM_ADDR': '1', 'GITHUB_RUN_ATTEMPT': '1', 'ANDROID_HOME': '/usr/local/lib/android/sdk', 'GITHUB_GRAPHQL_URL': 'https://api.github.com/graphql', 'ACCEPT_EULA': 'Y', 'USER': 'runner', 'PSModulePath': '/root/.local/share/powershell/Modules:/usr/local/share/powershell/Modules:/opt/microsoft/powershell/7/Modules:/usr/share/az_15.6.1', 'GITHUB_ACTION_PATH': '/home/runner/work/_actions/i2mint/epythet/master/actions/publish-github-pages', 'GITHUB_SERVER_URL': 'https://github.com', 'PIPX_HOME': '/opt/pipx', 'GECKOWEBDRIVER': '/usr/local/share/gecko_driver', 'CHROMEWEBDRIVER': '/usr/local/share/chromedriver-linux64', 'SHLVL': '1', 'ANDROID_SDK_ROOT': '/usr/local/lib/android/sdk', 'VCPKG_INSTALLATION_ROOT': '/usr/local/share/vcpkg', 'GITHUB_ACTOR_ID': '1906276', 'ACTIONS_ORCHESTRATION_ID': '2c4d0acc-d5a9-8b4c-9cce-4fad4e62c039.github-pages._\_default', 'RUNNER_TOOL_CACHE': '/opt/hostedtoolcache', 'ImageVersion': '20261129.15.1', 'Python3_ROOT_DIR': '/opt/hostedtoolcache/Python/3.12.16/x64', 'DOTNET_NOLOGO': '1', 'GITHUB_ARTIFACTS': '/home/runner/work/_temp/_runner_file_commands/artifacts_7567cb5d-b6e7-4e70-9399-75e9fca8c563', 'GITHUB_WORKFLOW_SHA': '848ce2375454f175ac69be2604ae03b494d6c645', 'GITHUB_REF_NAME': 'master', 'GITHUB_JOB': 'github-pages', 'LD_LIBRARY_PATH': '/opt/hostedtoolcache/Python/3.12.16/x64/lib', 'XDG_RUNTIME_DIR': '/run/user/1001', 'AZURE_EXTENSION_DIR': '/opt/az/azcliextensions', 'GOROOT_1_26_X64': '/opt/hostedtoolcache/go/1.26.11/x64', 'GITHUB_REPOSITORY': 'i2mint/py2http', 'Python2_ROOT_DIR': '/opt/hostedtoolcache/Python/3.12.16/x64', 'CHROME_BIN': '/usr/bin/google-chrome', 'ANDROID_NDK_ROOT': '/usr/local/lib/android/sdk/ndk/27.3.13750724', 'GITHUB_RETENTION_DAYS': '90', 'JOURNAL_STREAM': '10:13054', 'RUNNER_WORKSPACE': '/home/runner/work/py2http', 'GITHUB_ACTION_REPOSITORY': '', 'HCA_CLOUD_PROVIDER': 'azure', 'PATH': '/opt/hostedtoolcache/Python/3.12.16/x64/bin:/opt/hostedtoolcache/Python/3.12.16/x64:/snap/bin:/home/runner/.local/bin:/opt/pipx_bin:/home/runner/.cargo/bin:/home/runner/.config/composer/vendor/bin:/usr/local/.ghcup/bin:/home/runner/.dotnet/tools:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/snap/bin', 'GITHUB_BASE_REF': '', 'GHCUP_INSTALL_BASE_PREFIX': '/usr/local', 'CI': 'true', 'SWIFT_PATH': '/usr/share/swift/usr/bin', 'ImageOS': 'ubuntu26', 'GITHUB_REPOSITORY_OWNER': 'i2mint', 'GITHUB_HEAD_REF': '', 'GITHUB_ACTION_REF': '', 'ENABLE_RUNNER_TRACING': 'true', 'GITHUB_WORKFLOW': 'Continuous Integration', 'DEBIAN_FRONTEND': 'noninteractive', 'GITHUB_OUTPUT': '/home/runner/work/_temp/_runner_file_commands/set_output_7567cb5d-b6e7-4e70-9399-75e9fca8c563', 'AGENT_TOOLSDIRECTORY': '/opt/hostedtoolcache', '_': '/opt/hostedtoolcache/Python/3.12.16/x64/bin/epythet', 'EPYTHET_PROJECT_DIR': '/home/runner/work/py2http/py2http', 'EPYTHET_OVERRIDES': '{"api_generator": "autosummary"}', 'EPYTHET_BUILD_INFO': '{"schema_version": 1, "built_at": "2026-12-18T15:00:17Z", "package": {"name": "py2http", "version": "0.1.80", "display_name": "Py2http", "source": "setup.cfg"}, "git": {"available": true, "commit": "eba8c74b1cd7d590b9b73826407dad7cdca9409c", "short_commit": "eba8c74", "branch": "master", "tags": ["0.1.80"], "dirty": false, "remote_url": "https://github.com/i2mint/py2http", "commit_url": "https://github.com/i2mint/py2http/commit/eba8c74b1cd7d590b9b73826407dad7cdca9409c", "error": null}, "ci": {"provider": "github", "repository": "i2mint/py2http", "sha": "848ce2375454f175ac69be2604ae03b494d6c645", "sha_in_history": true, "ref": "refs/heads/master", "ref_name": "master", "run_id": "50321026399", "run_url": "https://github.com/i2mint/py2http/actions/runs/50321026399", "server_url": "https://github.com"}, "tools": {"epythet": "0.2.26", "sphinx": "9.1.1", "docutils": "0.22.4", "python": "3.12.16"}, "config": {"theme": "auto", "html_theme": "sphinxawesome_theme", "accent": "#186a23", "mode": "auto", "api_generator": "autosummary", "ignore": ["tests/", "scrap/", "examples/"], "agent_outputs": true, "aggregates": ["md"], "ai_artifacts": true, "provenance": true, "docs_dir": "docsrc"}, "site": {"modules_documented": null, "objects_documented": null}, "pypi": {"checked": true, "latest": "0.1.80", "relation": "same", "error": null}, "reproduce": "git clone https://github.com/i2mint/py2http && cd py2http\\\\ngit checkout eba8c74b1cd7d590b9b73826407dad7cdca9409c\\\\npip install \\\\"epythet==0.2.26\\\\"\\\\nepythet quickstart . --ignore tests/ scrap/ examples/", "warnings": [], "alignment": {"aligned": true, "notes": []}}', 'DOCUTILSCONFIG': '/home/runner/work/py2http/py2http/docsrc/docutils.conf', 'SPHINX_LLM_SUMMARY_EXTRA_BODY': '{"reasoning_effort": "none"}'}))

Switch debug logging on when `PY2HTTP_DEBUG` asks for it; whether it did.

* **Return type:**
  [`bool`](https://docs.python.org/3/builtins/functions.html#bool)

### py2http.logs.get_logger(suffix=None)

The `py2http` logger, or its child `py2http.<suffix>`.

* **Return type:**
  [`Logger`](https://docs.python.org/3/library/logging.html#logging.Logger)

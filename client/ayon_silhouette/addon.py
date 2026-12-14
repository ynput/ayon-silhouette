import os
from ayon_core.addon import AYONAddon, IHostAddon, IPluginPaths

from .version import __version__

SILHOUETTE_ADDON_ROOT = os.path.dirname(os.path.abspath(__file__))


class SilhouetteAddon(AYONAddon, IHostAddon, IPluginPaths):
    name = "silhouette"
    version = __version__
    host_name = "silhouette"

    def add_implementation_envs(self, env, app):
        # Set default values if are not already set via settings
        defaults = {"AYON_LOG_NO_COLORS": "1"}
        for key, value in defaults.items():
            if not env.get(key):
                env[key] = value

        # Add startup scripts
        script_key = "SFX_SCRIPT_IMPORTS"
        paths = env.get(script_key, "").split(os.pathsep)
        paths.append(os.path.join(SILHOUETTE_ADDON_ROOT, "startup"))

        # Ignore empty paths
        paths = [path for path in paths if path]
        env[script_key] = os.pathsep.join(paths)

        # Enforce `PYTHONPATH` into `SFX_SCRIPT_PATH` because Silhouette 2026+
        # does not automatically include `PYTHONPATH` into `sys.path` anymore.
        # See https://forum.borisfx.com/t/pythonpath-wiped-out-on-startup/23991
        pythonpath = env.get("PYTHONPATH", "")
        if pythonpath:
            script_path = env.get("SFX_SCRIPT_PATH", "")
            paths = []
            if script_path:
                paths.append(script_path)
            paths.append(pythonpath)
            env["SFX_SCRIPT_PATH"] = os.pathsep.join(paths)

    def get_workfile_extensions(self):
        return [
            ".sfx",
            # Silhouette doesn't natively support .zip but since the .sfx
            # projects are folders, we use zipped
            ".zip"
        ]

    def get_loader_action_plugin_paths(self, host_name):
        if host_name != self.host_name:
            return []
        return [
            os.path.join(SILHOUETTE_ADDON_ROOT, "plugins", "load_actions")
        ]

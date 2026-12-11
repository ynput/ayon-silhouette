import fx

from ayon_core.pipeline.load import LoadError
from ayon_silhouette.api import plugin


class SceneLoaderBase(plugin.SilhouetteImportLoader):
    """Load a 3D scene into a 3D Scene node (Silhouette 2025+).

    Silhouette 2025 imports only the point cloud and its camera from the
    file. Silhouette 2026 also imports cameras and meshes.
    """

    skip_discovery = True

    color = "orange"
    product_base_types = {"camera", "model", "pointcache", "animation"}
    product_types = product_base_types
    icon = "cube"
    representations = {"*"}

    node_type = "SceneNode"

    @classmethod
    def is_compatible_loader(cls, context):
        if fx.versionMajor < 2025:
            return False
        return super().is_compatible_loader(context)

    def can_import_to_node(self, node) -> bool:
        if not super().can_import_to_node(node):
            return False

        return node.isType("SceneNode")

    def _process_loaded(self, context, node):
        if node.property("scene").value is None:
            raise LoadError(
                "No 3D scene was imported from:\n"
                f"{self.filepath_from_context(context)}\n\n"
                "Silhouette 2025 only imports a point cloud and its camera,"
                " Silhouette 2026 and later also import cameras and meshes."
            )

        # Importing a scene renames the node to the file name
        node.label = context["product"]["name"]

    def update(self, container, context):
        node = container["_item"]
        label = node.label
        super().update(container, context)
        node.label = label


class AlembicSceneLoader(SceneLoaderBase):
    """Load an Alembic file into a 3D Scene node."""

    label = "Load 3D Scene (Alembic)"
    order = -5
    extensions = {"abc"}

    io_module = "Alembic"


class FBXSceneLoader(SceneLoaderBase):
    """Load an FBX file into a 3D Scene node."""

    label = "Load 3D Scene (FBX)"
    order = -4
    extensions = {"fbx"}

    io_module = "FBX"

from ayon_silhouette.api import plugin


class TrackPointsLoaderBase(plugin.SilhouetteImportLoader):
    """Load track points with the Silhouette IO module of the file format."""

    skip_discovery = True

    color = "orange"
    product_base_types = {"trackpoints"}
    product_types = product_base_types
    icon = "code-fork"
    representations = {"*"}

    # TODO: Support "Nuke"           # .nk
    # TODO: Support "Shake"          # .txt
    # TODO: Support "Simple Format"  # .txt

    def can_import_to_node(self, node) -> bool:
        if not super().can_import_to_node(node):
            return False

        return node.supportsChildType("Tracker")


class Nuke5TrackPointsLoader(TrackPointsLoaderBase):
    """Load Nuke 5 track points."""

    label = "Load Trackers (Nuke 5)"
    order = -5
    extensions = {"nk"}

    io_module = "Nuke 5"


class TrackPointsLoader(TrackPointsLoaderBase):
    """Load After Effects Corner-Pin track points."""

    label = "Load Trackers (After Effects Corner-Pin)"
    order = -4
    extensions = {"txt"}

    io_module = "After Effects Corner-Pin"

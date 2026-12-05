from ayon_silhouette.api import plugin


class TrackPointsLoader(plugin.SilhouetteImportLoader):
    """Load track points."""

    color = "orange"
    product_base_types = {"trackpoints"}
    product_types = product_base_types
    icon = "code-fork"
    label = "Load Trackers"
    order = -5
    representations = {"*"}
    extensions = {"nk"}

    io_module = "Nuke 5"
    # TODO: Support "Nuke"           # .nk
    # TODO: Support "Shake"          # .txt
    # TODO: Support "Simple Format"  # .txt

    def can_import_to_node(self, node) -> bool:
        if not super().can_import_to_node(node):
            return False

        return node.supportsChildType("Tracker")

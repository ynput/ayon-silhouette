from __future__ import annotations

import pyblish.api

from ayon_core.pipeline import publish


class ValidateRenderFrameRange(pyblish.api.InstancePlugin):
    """Validate the render frame range is inside the session frame range.

    Silhouette renders frames outside the session as copies of the first or
    last session frame. Extend the session frame range or reduce the render
    frame range (including handles).
    """

    label = "Render Frame Range"
    hosts = ["silhouette"]
    families = ["render"]
    order = pyblish.api.ValidatorOrder

    def process(self, instance):
        session = instance.context.data["silhouetteSession"]
        session_start = session.startFrame
        session_end = session_start + session.duration - 1

        start = int(instance.data["frameStartHandle"])
        end = int(instance.data["frameEndHandle"])
        if session_start <= start and end <= session_end:
            return

        raise publish.PublishValidationError(
            f"Render frame range {start}-{end} (including handles) is "
            f"outside the session frame range {session_start}-{session_end}."
            " Frames outside the session would render as copies of the first"
            " or last session frame."
        )

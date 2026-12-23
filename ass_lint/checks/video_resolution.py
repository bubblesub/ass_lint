from collections.abc import AsyncIterator

from ass_lint.common import BaseCheck, BaseResult, Violation
from ass_lint.util import (
    get_video_aspect_ratio,
    get_video_height,
    get_video_width,
)


class CheckVideoResolution(BaseCheck):
    async def run(self) -> AsyncIterator[BaseResult]:
        width = get_video_width(self.ctx.ass_file)
        height = get_video_height(self.ctx.ass_file)
        aspect_ratio = get_video_aspect_ratio(self.ctx.ass_file)
        if not width:
            yield Violation("Unknown video width.")
        if not height:
            yield Violation("Unknown video height.")
        if not aspect_ratio:
            yield Violation("Unknown aspect ratio.")

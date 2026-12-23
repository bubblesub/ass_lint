import re
from collections.abc import AsyncIterator

from ass_parser import AssEvent
from ass_tag_parser import ass_to_plaintext

from ass_lint.common import BaseEventCheck, BaseResult, Violation


class CheckDoubleWords(BaseEventCheck):
    async def run_for_event(
        self, event: AssEvent
    ) -> AsyncIterator[BaseResult]:
        text = ass_to_plaintext(event.text)

        for pair in re.finditer(r"(?<!\w)(\w+)\s+\1(?!\w)", text):
            word = pair.group(1)
            yield Violation(f"double word ({word})", [event])

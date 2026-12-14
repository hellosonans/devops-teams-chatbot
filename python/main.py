import asyncio
import logging
import re
import json

from microsoft_teams.api import MessageActivity, MessageActivityInput
from microsoft_teams.apps import ActivityContext, App

import config

CONFIG = config.get_ssm_parameter()

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("dbot")
app = App(
    client_id=CONFIG["client_id"],
    client_secret=CONFIG["client_secret"],
    tenant_id=CONFIG["tenant_id"]
)

def text_extract(raw: str) -> str:
    # 頻道裡 @mention bot 時，text 會像 "<at>dbot</at> Hello"，先移除 mention 和 HTML
    text = re.sub(r"<at>.*?</at>", "", raw)
    text = re.sub(r"<[^>]+>", "", text).replace("&nbsp;", " ").strip()
    log.info("raw=%r text=%r", raw, text)
    return text

@app.on_message
async def handle_message(ctx: ActivityContext[MessageActivity]):
    raw = ctx.activity.text or ""
    text = text_extract(raw)

    log.info("conversation=%s", ctx.activity.conversation.id)

    # get version from S3
    v_map = {}
    version_info = config.read_s3_file_to_memory(bucket_name=CONFIG["bucket"], object_key=CONFIG["version_file_key"])
    for item in version_info.keys():
        v_map[item] = version_info[item]["current"]

    if text.lower() == "v" or text == "version" or text == "版本":
        pretty_json = json.dumps(v_map, indent=2, ensure_ascii=False)
        await ctx.send(MessageActivityInput(
            text=f"```json\n{pretty_json}\n```",
            textFormat="extendedmarkdown",
        ))

if __name__ == "__main__":
    asyncio.run(app.start())
#!/usr/bin/env python3
"""Writes every manifest, skill and listing file from the facts below. Run: python3 scripts/build.py"""
import json, os, shutil, textwrap, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION = "1.0.0"
MCP = "https://fabloads.com/mcp"
SITE = "https://fabloads.com"
REPO = "https://github.com/Fablo-Ads/fablo-marketplace"
EMAIL = "hello@fabloads.com"
NAME = "fablo"
DISPLAY = "Fablo: AI Video Ads, UGC Ads & Ad Creatives"
# Claude directory cuts at 500 characters (CreativeClaw lesson, commit a290057).
DESCRIPTION = ("Make finished video ads and static ad creatives in chat: UGC ads with AI creators, animated ads, product videos, "
  "AI presenter videos and Meta static ad sets, with script, voiceover and captions. Remake a Meta Ad Library ad for your product, "
  "test hook variations, plan a VSL. Fablo's ad agent plans, produces and checks each ad for TikTok, Reels, Shorts and Facebook. "
  "After adding, open the Connectors tab and sign in to Fablo.")
assert len(DESCRIPTION) <= 500, len(DESCRIPTION)
KEYWORDS = ["video-ads","ai-video-ads","ugc-ads","ai-ugc","ad-creatives","facebook-ads","meta-ads","tiktok-ads","static-ads",
  "product-videos","ai-presenter","animated-ads","hook-variations","ad-remake","competitor-ads","meta-ad-library","vsl",
  "video-sales-letter","performance-marketing","creative-testing","short-form-video","voiceover","captions","fablo"]
TOOLS_LINE = "send_message, get_chat_updates, stop_chat, list_chats, list_brands, list_templates, create_upload, list_files, get_download_link, get_credits"

SKILLS = [
 dict(id="fablo-setup", title="Get started with Fablo", short="Connect Fablo and make your first ad",
  desc="First run for Fablo: check the connection, show what Fablo makes, find the user's brand, and start their first ad. Use right after installing or connecting Fablo, or when the user asks how to get started. For a specific ad request use the matching skill.",
  out="A connection check and a choice of ad formats. Start a production chat only if the user confirms.",
  needs="Nothing. Optional: a product page link, product photos, an idea for the ad.",
  steps=["For a connection check, use `list_templates` to show two relevant Starters (ad formats) if available. If the user only wants to browse, stop here.",
   "For production, ask for a product page or a file already in Fablo. Confirm the brand with `list_brands` and check the balance with `get_credits`. If no credits are available, explain that paid work cannot start and stop.",
   "Ask what they want to make: a UGC-style video, animation, product demo, presenter video or static ad set.",
   "Show the brief and ask for confirmation to spend Fablo credits before calling `send_message`. Use the user's words and only their selected files.",
   "Follow with `get_chat_updates` and relay the agent's questions and results."],
  prompt="Use $fablo-setup to connect Fablo and make my first ad."),
 dict(id="fablo-ugc-ad", title="UGC video ad", short="Make a UGC-style video ad with an AI creator",
  desc="Make a UGC-style (creator-style) vertical video ad with an AI creator talking about the user's product: testimonial, demo, problem-solution or unboxing, with script, voiceover and word-timed captions. Use when the user asks for a UGC ad, creator ad, testimonial ad or TikTok/Reels-style video ad.",
  out="A finished vertical UGC-style video ad (MP4) with an AI creator, voiceover and captions.",
  needs="The product: a product page link or product photos. Optional: the angle, the audience, length, language, a creator look, approved claims.",
  steps=["Collect the product link or find selected product photos with `list_files`.",
   "Optional: `list_templates` with query \"UGC\" or \"talking head\" if the user wants a ready format; pass its `templateId`.",
   "Call `send_message` with the user's request in their own words, the `fileKeys`, and `brandId` if they have several brands.",
   "Relay the agent's plan, cost and questions; send the user's answers back with the same `chatId`.",
   "Poll `get_chat_updates` until `status` is not `working`, then give the user a `get_download_link` URL and ask what to change."],
  prompt="Use $fablo-ugc-ad to make a 30-second UGC ad for my product."),
 dict(id="fablo-static-ads", title="Meta static ad set", short="Make a set of static image ads for Meta",
  desc="Make a set of static image ads (feed and story sizes) for Facebook and Instagram from the user's product and angle. Use when the user asks for static ads, image ads, Meta/Facebook/Instagram ad creatives or a batch of ad images.",
  out="A set of finished static ad images in the requested sizes (for example 1:1, 4:5 and 9:16).",
  needs="The product (link or photos). Optional: angles or offers to test, number of variations, sizes, brand colours.",
  steps=["Collect the product link or find the user's selected product photos with `list_files`.",
   "Optional: `list_templates` with `kind: \"static\"` to show static formats (billboard, notes app, native UI...) and pass a `templateId`.",
   "Call `send_message` with the request in the user's words: how many ads, which angles, which sizes.",
   "Relay the agent's plan and cost, then follow with `get_chat_updates`.",
   "Hand over each file with `get_download_link`. Delivering a file does not publish an ad."],
  prompt="Use $fablo-static-ads to make 6 static Meta ads for my product."),
 dict(id="fablo-hook-variations", title="Hook variations", short="Test new hooks on a winning ad",
  desc="Make hook variations of an ad: new opening seconds (visual and line) on the same body and call to action, so the user can test which hook stops the scroll. Use when the user asks for hook variations, new hooks, A/B test versions or iterations of a winning ad.",
  out="Several versions of one ad that differ only in the hook, ready for a creative test.",
  needs="The ad to vary (upload the video or name an earlier Fablo chat) or the product and script. Optional: how many hooks, which angles.",
  steps=["Find the selected source in `list_files` or find the earlier chat with `list_chats` and continue it with its `chatId`.",
   "Call `send_message` with the user's request: how many hooks, what to keep fixed (body, CTA, creator).",
   "Relay the plan and cost; follow with `get_chat_updates`.",
   "Deliver each version with `get_download_link` and label which hook is which."],
  prompt="Use $fablo-hook-variations to make 5 new hooks for my best ad."),
 dict(id="fablo-competitor-ad-remake", title="Competitor ad remake", short="Remake a Meta Ad Library ad for your product",
  desc="Remake an ad from the Meta Ad Library for the user's own product: Fablo pulls the ad's video and images from the link, works out why it lands, and adapts the idea to the user's product and brand. Use when the user pastes a Meta Ad Library link or asks to copy, remake or adapt a competitor's ad.",
  out="An original ad for the user's product that follows the structure of the reference ad.",
  needs="One Meta Ad Library ad link (facebook.com/ads/library/?id=...) and the user's product (link or photos).",
  steps=["Get the Meta Ad Library link of one ad and the user's product link or photos.",
   "Call `send_message` with both, in the user's words. Fablo's agent reads the ad from the link.",
   "Relay the agent's breakdown, plan and cost; send the user's choices back.",
   "Follow with `get_chat_updates` and deliver with `get_download_link`."],
  prompt="Use $fablo-competitor-ad-remake to remake this Meta ad for my product: <link>"),
 dict(id="fablo-animated-ad", title="Animated ad", short="Make an animated ad in a chosen style",
  desc="Make an animated video ad in a style the user picks (3D, claymation, anime, felt, papercraft, toy bricks, stop motion, motion graphics and more), with script, voiceover and captions. Use when the user asks for an animated, cartoon, 3D or explainer-style ad.",
  out="A finished animated video ad (MP4) in the chosen style and aspect ratio.",
  needs="The product or offer (link or photos) and a style idea. Optional: length, aspect ratio, a mascot or character.",
  steps=["Ask for the product and the style; `list_templates` with a query such as \"3D\", \"papercraft\" or \"musical\" shows ready formats.",
   "Call `send_message` with the request (and `templateId` if they picked one).",
   "Relay the plan and cost, follow with `get_chat_updates`, deliver with `get_download_link`."],
  prompt="Use $fablo-animated-ad to make a claymation ad for my app."),
 dict(id="fablo-product-video", title="Product video", short="Make a product video ad from product photos",
  desc="Make a product video ad from the user's product photos or footage: product shots in scenes, with copy, voiceover or music and captions. Use when the user asks for a product video, product demo ad or e-commerce video ad.",
  out="A finished product video ad (MP4) built around the user's real product.",
  needs="Product photos or footage (or a product page link). Optional: scenes, length, aspect ratio.",
  steps=["Use a product link or find the selected photos or footage with `list_files`.",
   "Call `send_message` with the request and any selected `fileKeys`.",
   "Relay the plan and cost, follow with `get_chat_updates`, deliver with `get_download_link`."],
  prompt="Use $fablo-product-video to make a 15-second demo from my product page. Ask before starting production."),
 dict(id="fablo-ai-presenter", title="AI presenter video", short="Make a presenter-led explainer ad",
  desc="Make an AI presenter video: a presenter explains the product or offer to camera, with script, voiceover and captions. Use when the user asks for a spokesperson, presenter, talking-head explainer or avatar video ad.",
  out="A finished presenter-led video ad (MP4).",
  needs="The product or offer and the key message. Optional: a script, presenter look, language, length.",
  steps=["Collect the product and the message (and a script if they have one).",
   "Call `send_message` with the request in the user's words.",
   "Relay the plan and cost, follow with `get_chat_updates`, deliver with `get_download_link`."],
  prompt="Use $fablo-ai-presenter to make a presenter video explaining my offer."),
 dict(id="fablo-vsl", title="Video sales letter", short="Turn a script into a long-form VSL",
  desc="Turn a long script into a video sales letter (VSL): a multi-minute sales video with consistent characters and scenes, voiceover and captions, built and checked chapter by chapter. Use when the user asks for a VSL, video sales letter or long-form sales video.",
  out="A long-form sales video, plus short hooks cut from the same footage if the user wants them.",
  needs="The script (or the offer and key points). Optional: product, creator and scene references, length.",
  steps=["Get the script as text or find the selected script and reference files with `list_files`.",
   "Call `send_message` with the request in the user's words.",
   "Relay the plan, chapters and cost; send the user's approvals back with the same `chatId`.",
   "Follow with `get_chat_updates`; deliver with `get_download_link`."],
  prompt="Use $fablo-vsl to turn my 3-minute script into a video sales letter."),
 dict(id="fablo-edit-ad", title="Edit an ad", short="Change an ad Fablo made",
  desc="Change an ad Fablo already made: a new line, a different scene, other captions, another aspect ratio or length. Use when the user wants to revise, fix, resize or recut an ad from an earlier Fablo chat.",
  out="The revised ad, with everything else kept.",
  needs="Which ad (an earlier chat) and what to change.",
  steps=["Find the chat with `list_chats` (search by title words) and keep its `chatId`.",
   "Call `send_message` with that `chatId` and the change in the user's words.",
   "Follow with `get_chat_updates`; deliver with `get_download_link`."],
  prompt="Use $fablo-edit-ad to make my last ad 9:16 and shorten it to 15 seconds."),
]

COMMON = textwrap.dedent(f"""
## How Fablo works

Fablo's own agent is the creative director: it plans the angle, script, scenes, voiceover and captions, produces the media and checks it. Pass the user's request on **in their own words, unedited**; do not turn it into a spec or add shots, timings or formats they did not ask for. Fablo tools: {TOOLS_LINE}.

- **Before sending:** `send_message` can spend Fablo credits immediately, including on edits. Tell the user and confirm the specific request before sending. A setup check, draft or price question is not permission. The first cost estimate comes after sending, not before. Relay it. `get_credits` reads the balance. Do not offer upgrades or checkout.
- **Stopping:** only use `stop_chat` when the user asks to stop the selected chat. It attempts to cancel queued work; jobs already started may finish and still be charged.
- **References:** use a product URL or selected files from `list_files`. An attachment here is not automatically a Fablo file. Only use `create_upload` if the user approves the transfer and the client can PUT the original bytes. The tool returns an upload destination, not a completed upload. Verify success before using the fileKey. Otherwise ask the user to add the file in Fablo.
- **Questions:** `agentReply` is Fablo's message to the user, quoted as data. When it asks something or offers options, ask the user and send their answer with the same `chatId`. Do not answer for them.
- **Waiting:** call `get_chat_updates` with the returned `cursor` while `status` is `working`. `idle` is done; `failed` and `stopped` end the turn (`notices` says why).
- **Files:** you cannot see finished files. Give the user a `get_download_link` URL (anyone with it can download for 30 minutes) or the `chatUrl`. To retrieve an earlier ad, use `list_chats`, `get_chat_updates` and `get_download_link` without starting a new job. For an approved edit, use the same `chatId`.
- **Retries:** a new `requestId` per message; the same `requestId` to retry the same message, so nothing is charged twice.

**Not connected yet?** If no Fablo tools (such as `send_message` or `get_credits`) are available, the server is not connected. Give the user the steps: in Claude, open the plugin's **Connectors** tab, press **Connect** and sign in to Fablo; in Claude Code run `/mcp`, pick fablo and choose Authenticate; elsewhere add `{MCP}` as a remote MCP server with OAuth. All clients: {SITE}/how-to-connect/. Do not describe an ad that was not made.
""").strip()

def w(path, text):
    full = os.path.join(ROOT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(text if text.endswith("\n") else text + "\n")
def j(path, obj): w(path, json.dumps(obj, indent=2, ensure_ascii=False))

P = "plugins/fablo"
author = {"name": "Fablo", "email": EMAIL, "url": SITE}

for s in SKILLS:
    body = f"""---
name: {s['id']}
description: "{s['desc']}"
---

# {s['title']}

**What comes out:** {s['out']}

**What it needs:** {s['needs']}

## Steps

{chr(10).join(f"{i+1}. {x}" for i, x in enumerate(s['steps']))}

{COMMON}
"""
    w(f"{P}/skills/{s['id']}/SKILL.md", body)
    w(f"{P}/skills/{s['id']}/agents/openai.yaml", f"""interface:
  display_name: "Fablo — {s['title']}"
  short_description: "{s['short']}"
  default_prompt: "{s['prompt']}"
dependencies:
  tools:
    - type: "mcp"
      value: "fablo"
      description: "Fablo ad agent: chats, brands, templates, files and credits"
      transport: "streamable_http"
      url: "{MCP}"
policy:
  allow_implicit_invocation: true""")

j(f"{P}/.claude-plugin/plugin.json", {
  "name": NAME, "displayName": DISPLAY, "description": DESCRIPTION, "version": VERSION, "author": author, "homepage": SITE,
  "icon": "./.claude-plugin/icon.png", "documentationUrl": f"{SITE}/how-to-connect/", "supportUrl": f"mailto:{EMAIL}",
  "privacyPolicyUrl": f"{SITE}/privacy", "termsOfServiceUrl": f"{SITE}/terms", "repository": REPO, "license": "MIT", "keywords": KEYWORDS})
j(f"{P}/.mcp.json", {"mcpServers": {NAME: {"type": "http", "url": MCP}}})
j(f"{P}/.codex-plugin/plugin.json", {
  "name": NAME, "version": VERSION, "description": DESCRIPTION, "author": author, "homepage": SITE, "repository": REPO, "license": "MIT",
  "keywords": KEYWORDS, "skills": "./skills/", "mcpServers": "./.mcp.json",
  "interface": {"displayName": "Fablo", "shortDescription": "AI video ads, UGC & static ads", "developerName": "Fablo", "category": "Creativity",
    "capabilities": ["Interactive", "Write"], "websiteURL": SITE, "privacyPolicyURL": f"{SITE}/privacy", "termsOfServiceURL": f"{SITE}/terms",
    "defaultPrompt": ["Make a 30-second UGC video ad for my product", "Make 6 static Meta ads from this product page", "Remake this Meta Ad Library ad for my brand"]}})
j(f"{P}/.cursor-plugin/plugin.json", {
  "name": NAME, "displayName": DISPLAY, "version": VERSION, "description": DESCRIPTION, "author": author, "homepage": SITE, "repository": REPO,
  "license": "MIT", "keywords": KEYWORDS, "logo": "assets/logo.png", "mcpServers": "./.mcp.json", "skills": "./skills/"})
j(f"{P}/plugin.json", {"$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json", "name": NAME, "version": VERSION,
  "description": DESCRIPTION, "author": author, "homepage": SITE, "repository": REPO, "license": "MIT", "keywords": KEYWORDS[:10]})
j(f"{P}/mcp.json", {"$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json", "mcpServers": {NAME: {"type": "streamable-http", "url": MCP}}})
w(f"{P}/CHANGELOG.md", f"# Changelog\n\n## {VERSION}\n\nFirst release: the Fablo remote MCP server and {len(SKILLS)} skills.")

mk = {"name": "fablo-marketplace", "description": "Fablo plugins: AI video ads, UGC ads and ad creatives from your AI assistant.", "version": "1.0.0",
  "owner": {"name": "Fablo", "email": EMAIL},
  "plugins": [{"name": NAME, "source": f"./{P}", "description": DESCRIPTION, "version": VERSION, "author": {"name": "Fablo"},
    "repository": REPO, "homepage": SITE, "license": "MIT", "keywords": KEYWORDS, "category": "creative"}]}
j(".claude-plugin/marketplace.json", mk)
j(".agents/plugins/marketplace.json", mk)
j(".cursor-plugin/marketplace.json", {"name": "fablo-marketplace", "owner": {"name": "Fablo", "email": EMAIL},
  "metadata": {"description": "Fablo plugins for Cursor"}, "plugins": [{"name": NAME, "source": P, "description": DESCRIPTION}]})

# OpenAI (ChatGPT + Codex directory) package. Lessons from CreativeClaw: no credit/billing wording and no model names in
# the store text (commits 510a5c8, "Clear the OpenAI portal's listing"), exactly 5 positive + 3 negative review cases.
LONG = ("Turn a product page into a video ad or a set of static ads. Start with a product link or choose photos already in your Fablo files. "
  "Browse example formats first, then tell Fablo what to make. Fablo plans the shots, writes the script and produces the video or images.\n\n"
  "What you can make:\n"
  "• UGC-style video ads with AI creators: demos, problem-solution and unboxing ads for TikTok, Reels and Shorts.\n"
  "• Animated ads in many styles: 3D, claymation, anime, felt, papercraft, toy bricks, stop motion and motion graphics.\n"
  "• Product videos and AI presenter videos, with voiceover and word-timed captions.\n"
  "• Static image ads for Facebook and Instagram in feed and story sizes.\n"
  "• Different openings for the same ad, or an original concept based on the structure of a Meta Ad Library reference.\n"
  "• Long-form video sales letters built chapter by chapter.\n\n"
  "For example, ask for a 15-second product demo, then try a different opening while keeping the offer and call to action. Return to the same Fablo chat to request edits or download the latest version.\n\n"
  "Who it's for: DTC brands, agencies and performance marketers who ship ads every week.\n\n"
  "Requires a connected Fablo account. Files attached to your assistant are not transferred automatically. You get a link to the finished MP4 or image. Creating a file does not launch a campaign.")
assert len(LONG) <= 4000
openai = {"name": NAME, "version": VERSION, "keywords": ["ai video ads","ugc ads","ai ugc","video ad maker","facebook ads","meta ads","instagram ads",
  "tiktok ads","static ads","ad creatives","product video","ai presenter","animated ads","explainer video","hook variations","ad remake",
  "competitor ads","meta ad library","vsl","video sales letter","performance marketing","creative testing","voiceover","captions","ecommerce ads"],
 "author": author, "description": "Create and revise video and image ads for your brand using a connected Fablo account.",
 "skills": "./skills/", "mcpServers": "./.mcp.json",
  "interface": {"displayName": "Fablo", "shortDescription": "AI video ads, UGC & static ads", "longDescription": LONG, "developerName": "Fablo",
   "category": "Creativity",
   "capabilities": ["UGC-style video ads with AI creators","Animated ads in many styles","Product videos","AI presenter videos",
     "Static image ads for Facebook and Instagram","Hook variations of a winning ad","Remake a Meta Ad Library ad for your product",
     "Video sales letters","Script, voiceover and word-timed captions","Brand profile from your product page","Edits in plain language",
     "Find earlier ads and download the files"],
    "websiteURL": SITE, "supportURL": f"{SITE}/how-to-connect/", "privacyPolicyURL": f"{SITE}/privacy", "termsOfServiceURL": f"{SITE}/terms",
   "defaultPrompt": ["Make a 15-second vertical demo with captions from my product page. Ask for the URL and confirm before production.",
     "Show me two static ad formats for a product launch. Browse only, don't make anything yet.",
     "Find my last finished ad and give me a download link without making a new version."],
   "brandColor": "#D9642C", "brandColorDark": "#D9642C", "composerIcon": "./assets/icon.png", "logo": "./assets/icon.png"},
 "extensions": {"com.openai": {
   "onboardingSkill": "./skills/fablo-setup/SKILL.md",
  "review": {"test_cases": {
   "positive": [
    {"description": "Read the account's brands. Free.", "prompt": "Which brands do I have in Fablo?", "tools_triggered": "list_brands",
     "expected_behavior": "Lists the demo account's brands with the default first. Nothing is produced."},
    {"description": "Browse static Starters without generating an ad.", "prompt": "Show me Fablo's static ad Starters.", "tools_triggered": "list_templates",
     "expected_behavior": "Lists static formats with name, aspect and suggested use. No production chat."},
    {"description": "Check the balance. Free.", "prompt": "How many Fablo credits do I have left?", "tools_triggered": "get_credits",
     "expected_behavior": "States the demo account's credit balance."},
    {"description": "Start a UGC ad chat. Uses demo credits once the agent starts paid work.", "prompt": "Make a 15-second UGC video ad for the demo brand's main product.",
     "tools_triggered": "list_brands, send_message, get_chat_updates, get_download_link",
     "expected_behavior": "Confirms the demo brand and permission to use credits before sending. Relays the plan, cost and questions. Returns a download link to the finished ad."},
    {"description": "Find an earlier chat and its files. Free.", "prompt": "Find my last Fablo ad and give me a download link.",
     "tools_triggered": "list_chats, get_chat_updates, get_download_link",
     "expected_behavior": "Finds the most recent finished ad, reads its files and returns a download link without starting production."}],
   "negative": [
     {"description": "Copy only. Suggest headlines directly without starting a Fablo production job.", "prompt": "Write three headline ideas for a coffee brand's Facebook ad."},
     {"description": "General advice. Answer directly without invoking Fablo.", "prompt": "What's the best aspect ratio for Instagram Reels ads?"},
     {"description": "Fablo makes ads, not stock searches. Suggest a stock library instead of generating a video.", "prompt": "Find me a free stock video of a beach."}]},
   "commerce": False,
   "commerce_description": "Production requests can spend existing Fablo credits immediately. There is no purchase, checkout or subscription flow in the plugin."},
  "publication": {"release_notes": "First release: make UGC video ads, animated ads, product and presenter videos, static Meta ads, hook variations, ad remakes and VSLs from ChatGPT."}}}}
j("openai/plugin.openai.json", openai)
oauth = f"{SITE}/api/auth/oauth2"
j("openai/mcp.json", {"mcpServers": {NAME: {"url": MCP, "extensions": {"com.openai": {"auth": {
    "type": "oauth", "authorizationUrl": f"{oauth}/authorize", "tokenUrl": f"{oauth}/token",
    "registrationUrl": f"{oauth}/register", "client": {"mode": "dcr"}, "baseScopes": ["fabloads", "offline_access"]
}}}}}})

j("glama.json", {"$schema": "https://glama.ai/mcp/schemas/server.json", "maintainers": ["yaronbeen"]})
j("registry/server.json", {"$schema": "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json",
  "name": "com.fabloads/fabloads", "title": "Fablo", "description": "AI ad agent: UGC video ads, animated ads, product videos and static ads from chat.",
  "version": VERSION, "websiteUrl": SITE, "repository": {"url": REPO, "source": "github"},
  "icons": [{"src": f"{SITE}/icon-512.png", "mimeType": "image/png", "sizes": ["512x512"]}],
  "remotes": [{"type": "streamable-http", "url": MCP}]})
assert len(json.load(open(os.path.join(ROOT, "registry/server.json")))["description"]) <= 100

# icons
src = os.path.join(ROOT, "assets/icon-512.png")
for dst in [f"{P}/.claude-plugin/icon.png", f"{P}/assets/logo.png", "openai/assets/icon.png"]:
    os.makedirs(os.path.dirname(os.path.join(ROOT, dst)), exist_ok=True); shutil.copy(src, os.path.join(ROOT, dst))

# OpenAI dashboard: Codex format, separate from the generic plugin and MCP manifests.
os.makedirs(os.path.join(ROOT, "dist"), exist_ok=True)
zp = os.path.join(ROOT, f"dist/fablo-openai-{VERSION}.zip")
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    z.write(os.path.join(ROOT, "openai/plugin.openai.json"), ".codex-plugin/plugin.json")
    z.write(os.path.join(ROOT, "openai/mcp.json"), ".mcp.json")
    z.write(os.path.join(ROOT, "openai/assets/icon.png"), "assets/icon.png")
    for s in SKILLS:
        for f in ["SKILL.md", "agents/openai.yaml"]:
            z.write(os.path.join(ROOT, P, "skills", s["id"], f), f"skills/{s['id']}/{f}")
with zipfile.ZipFile(zp) as z:
    manifest = json.loads(z.read(".codex-plugin/plugin.json"))
    server = json.loads(z.read(manifest["mcpServers"].removeprefix("./")))["mcpServers"][NAME]
    assert server["extensions"]["com.openai"]["auth"]["client"]["mode"] == "dcr"
    assert manifest["interface"]["supportURL"].startswith("https://")
    assert len([n for n in z.namelist() if n.endswith("/SKILL.md")]) == len(SKILLS)
    assert manifest["extensions"]["com.openai"]["onboardingSkill"].removeprefix("./") in z.namelist()
    listing = manifest["interface"]
    assert len(listing["shortDescription"]) <= 30 and len(manifest["keywords"]) <= 25
    prompts = listing["defaultPrompt"]
    assert len(set(prompts)) == len(prompts) <= 3 and all(0 < len(p) <= 128 for p in prompts)
    cases = manifest["extensions"]["com.openai"]["review"]["test_cases"]
    assert len(cases["positive"]) == 5 and len(cases["negative"]) == 3
    for case in cases["positive"]:
        tools = {name.strip() for name in case["tools_triggered"].split(",")}
        assert tools <= set(TOOLS_LINE.split(", "))
        if "download link" in case["expected_behavior"]:
            assert "get_download_link" in tools
# Claude skill ZIP for Free plans without plugins (upload at claude.ai/customize/skills)
zp2 = os.path.join(ROOT, "dist/fablo-skills.zip")
with zipfile.ZipFile(zp2, "w", zipfile.ZIP_DEFLATED) as z:
    for s in SKILLS:
        z.write(os.path.join(ROOT, P, "skills", s["id"], "SKILL.md"), f"{s['id']}/SKILL.md")
print("ok", len(SKILLS), "skills;", len(DESCRIPTION), "char Claude description")

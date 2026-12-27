#!/usr/bin/env python3
"""Build portable skills and plugin archives from this repository. Python 3.9+, stdlib only."""
import json
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
MODES = ("strategy", "critical", "brainstorm", "copywriter", "creative",
         "brand", "media-buyer", "analytics", "growth", "business", "seo", "run")
CORE = ("constitution.md", "knowledge.md", "conflicts.md", "metrics.md", "sources.md",
        "short-form-content.md", "short-form-measurement.md", "content-positioning-and-conversion.md",
        "youtube-strategy-and-packaging.md", "lesson-source-register.md",
        "brand-review-and-campaign-planning.md",
        "competitive-and-prospecting-research.md",
        "conversion-experience-and-experiments.md",
        "creative-production-handoff.md",
        "customer-evidence-and-planning.md",
        "editorial-and-content-operations.md",
        "marketing-supplement-source-register.md",
        "measurement-and-decision-qa.md",
        "offer-and-pricing.md",
        "paid-ads-and-creative-qa.md",
        "revenue-operations-and-retention.md",
        "seo-and-site-discovery.md",
        "lifecycle-messaging-and-launch.md",
        "partnerships-community-and-sales.md")

def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

def archive(folder, target, include_folder=False):
    target.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(folder.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(folder.parent if include_folder else folder).as_posix())

def skill_text(mode):
    original = (ROOT / "skills" / mode / "SKILL.md").read_text(encoding="utf-8")
    original = re.sub(r"(?m)^name: .+$", "name: mr-marketer-" + mode, original, count=1)
    original = re.sub(r"(?m)^disable-model-invocation: true\n", "", original, count=1)
    start = original.index("## بدء التشغيل")
    finish = original.index("## المدخلات", start)
    guard = ("## بدء التشغيل\nاقرأ من مجلد هذه المهارة ملفات "
             "`references/core/constitution.md` و`references/core/conflicts.md` و"
             "`references/core/knowledge.md` و`references/core/sources.md`؛ "
             "اقرأ `references/core/metrics.md` عند الحساب والتحليل. "
             "إذا لم تتوفر الملفات، لا تدّع تطبيقها. نفّذ هذه المهارة فقط عند طلبها صراحةً "
             "أو عند تفويض المنسق المركزي لها. المهمة هي طلب المستخدم الحالي.\n\n")
    result = original[:start] + guard + original[finish:]
    if mode == "run":
        result = result.replace("اقرأ SKILL.md لكل مهارة مختارة من مجلد skills",
                                "اقرأ references/modes/<mode>.md لكل مهارة مختارة")
    return result

def main():
    DIST.mkdir(exist_ok=True)
    skills = DIST / "portable-skills"
    # Refresh only generated folders; no user config or installed skills are touched.
    if skills.exists():
        shutil.rmtree(skills)
    for mode in MODES:
        folder = skills / ("mr-marketer-" + mode)
        write(folder / "SKILL.md", skill_text(mode))
        for filename in CORE:
            dest = folder / "references" / "core" / filename
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / "core" / filename, dest)
        if mode == "run":
            for other in MODES:
                if other != "run":
                    body = skill_text(other).split("---", 2)[2]
                    body = body[body.index("## المدخلات"):]
                    write(folder / "references" / "modes" / (other + ".md"), body)
        archive(folder, DIST / "skill-zips" / (folder.name + ".zip"), include_folder=True)
    market = DIST / "openai-marketplace"
    plugin = market / "plugins" / "mr-marketer"
    if plugin.exists():
        shutil.rmtree(plugin)
    shutil.copytree(skills, plugin / "skills")
    manifest = {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": "mr-marketer", "version": "1.2.0",
        "description": "Arabic marketing workflows with 12 skills and a shared knowledge core",
        "repository": "https://github.com/mosa0in/Mr-Marketer-OS",
        "extensions": {"com.openai": {"interface": {
            "displayName": "Mr. Marketer OS",
            "shortDescription": "12 Arabic marketing skills",
            "longDescription": "Strategy, brand, copywriting, creative direction, media buying, growth, analytics and more.",
            "developerName": "mosa0in", "category": "Productivity"
        }}}
    }
    write(plugin / "plugin.json", json.dumps(manifest, indent=2) + "\n")
    catalog = {"name": "mr-marketer-marketplace", "interface": {"displayName": "Mr. Marketer OS"},
               "plugins": [{"name": "mr-marketer", "source": {"source": "local", "path": "./plugins/mr-marketer"},
                            "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                            "category": "Productivity"}]}
    write(market / ".agents" / "plugins" / "marketplace.json", json.dumps(catalog, indent=2) + "\n")
    catalog["plugins"][0]["source"]["path"] = "./dist/openai-marketplace/plugins/mr-marketer"
    write(ROOT / ".agents" / "plugins" / "marketplace.json", json.dumps(catalog, indent=2) + "\n")
    archive(plugin, DIST / "mr-marketer-openai.zip")
    sections = ["# Mr. Marketer OS — portable reference\n"
                "Use the named mode only when requested; apply the shared core first. "
                "Slash strings are aliases, not registered commands."]
    for filename in CORE:
        sections.append("\n# Core: " + filename + "\n" + (ROOT / "core" / filename).read_text(encoding="utf-8"))
    for mode in MODES:
        body = skill_text(mode).split("---", 2)[2]
        body = body[body.index("## المدخلات"):]
        body = body.replace("اقرأ references/modes/<mode>.md لكل مهارة مختارة",
                            "اقرأ قسم Mode المطابق لكل مهارة مختارة في هذا المرجع")
        sections.append("\n# Mode: " + mode + "\n" + body)
    write(DIST / "mr-marketer-reference.md", "\n".join(sections))
    print("Built 12 standalone skills, 12 skill ZIPs, OpenAI plugin ZIP and local marketplace, and a chat reference in", DIST)

if __name__ == "__main__":
    main()

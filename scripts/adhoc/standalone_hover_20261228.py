"""HabitatMech #2532, 2026-12-28. Add previews to the standalone map download.

Read the current validated text map. With --write, select a new immutable
generation with unchanged point bytes. Run with uv run from the repository root.
"""

import argparse
import json
import shutil
import tempfile
from pathlib import Path

from habitatmech.text_map_site import prepare_text_map

ROOT = Path(__file__).resolve().parents[2]
PREVIEW = """const preview=document.createElement('div');
preview.setAttribute('role','tooltip');preview.hidden=true;
preview.style.cssText='position:fixed;pointer-events:none;background:#17252e;color:white;'+
  'padding:.5rem;border-radius:.4rem;width:max-content;\
max-width:min(26rem,calc(100vw - 2rem));overflow-wrap:anywhere';
c.after(preview);
function hidePreview(){preview.hidden=true;}
function nearestPoint(event){
  const b=c.getBoundingClientRect(),x=event.clientX-b.left-c.clientLeft,y=event.clientY-b.top-c.clientTop;
  let nearest=null,distance=225;
  const scaleX=c.clientWidth/c.width,scaleY=c.clientHeight/c.height;
  for(const [px,py,r] of displayed){
    const d=(x-px*scaleX)**2+(y-py*scaleY)**2;
    if(d<distance){distance=d;nearest=r;}
  }
  return nearest;
}
c.addEventListener('pointermove',event=>{
  const row=event.pointerType==='touch'||event.buttons?null:nearestPoint(event);
  if(!row){hidePreview();return;}
  preview.textContent=row.label+' ('+row.identifier+')';
  preview.style.left='0px';preview.style.top='0px';
  preview.hidden=false;
  const x=event.clientX+12,y=event.clientY+12;
  preview.style.left=Math.max(6,Math.min(x,document.documentElement.clientWidth-preview.offsetWidth-6))+'px';
  preview.style.top=Math.max(6,Math.min(y,innerHeight-preview.offsetHeight-6))+'px';
});
for(const type of ['pointerleave','pointercancel','pointerdown'])c.addEventListener(type,hidePreview);
for(const type of ['resize','scroll','pagehide'])window.addEventListener(type,hidePreview);
search.addEventListener('input',hidePreview);
document.addEventListener('keydown',event=>{if(event.key==='Escape')hidePreview();});
c.addEventListener('click',event=>{
const nearest=nearestPoint(event);
"""


def refresh(write):
    with prepare_text_map(ROOT) as ready:
        pipeline = ready.pipeline
        source = ready.source / ready.expected_bundle
        manifest = pipeline.validate_bundle(source, input_path=ready.inputs)
        points = source / "points.json"
        html = (source / "index.html").read_text(encoding="utf-8")
        if PREVIEW in html:
            print("Already selected", source.name)
            return
        original = pipeline.render_html(
            "Semantic text map", json.loads(points.read_bytes()), manifest["coverage"]["total"]
        )
        if html != original or "pointermove" in html:
            raise ValueError("Expected the unmodified click-only standalone template")
        start = html.index("c.addEventListener('click',event=>{")
        end = html.index("if(nearest){", start)
        with tempfile.TemporaryDirectory(dir=ready.source) as work:
            stage = Path(work) / "bundle"
            stage.mkdir()
            shutil.copyfile(points, stage / points.name)
            (stage / "index.html").write_text(html[:start] + PREVIEW + html[end:], encoding="utf-8")
            manifest["files"]["index.html"] = pipeline.digest_file(stage / "index.html")
            pipeline.atomic_json(stage / "manifest.json", manifest)
            pipeline.validate_bundle(stage, input_path=ready.inputs)
            dest = ready.source / pipeline.manifest_identity(manifest)
            if write:
                if dest.exists():
                    pipeline.validate_bundle(dest, input_path=ready.inputs)
                    if (dest / "manifest.json").read_bytes() != (stage / "manifest.json").read_bytes():
                        raise ValueError("Existing generation differs")
                else:
                    stage.rename(dest)
                if pipeline.current_bundle(ready.source) != source:
                    raise ValueError("Map changed during refresh")
                pipeline.atomic_json(ready.source / "current.json", {
                    "bundle": dest.name,
                    "manifest_sha256": pipeline.digest_file(dest / "manifest.json"),
                })
                assert pipeline.current_bundle(ready.source) == dest
            print("Selected" if write else "Would select", dest.name, manifest["coverage"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    refresh(parser.parse_args().write)

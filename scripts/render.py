"""Run inside Blender with a textured, lit scene and an existing camera."""
import argparse
import sys
from pathlib import Path

import bpy

parser = argparse.ArgumentParser()
parser.add_argument("--camera", required=True)
parser.add_argument("--shot", choices=("cover", "detail", "reference"), required=True)
parser.add_argument("--out", type=Path, required=True)
parser.add_argument("--draft", action="store_true")
parser.add_argument("--long-edge", type=int, default=2560)
parser.add_argument("--samples", type=int, default=192)
args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
scene = bpy.context.scene
cam = scene.objects.get(args.camera)
if not cam or cam.type != "CAMERA":
    parser.error("Select a camera in the active scene")
if args.samples < 1 or args.long_edge < 2560:
    parser.error("Expected positive samples and a final long edge >= 2560")
scene.camera = cam
cam.data.dof.use_dof = False
r = scene.render
r.engine = "CYCLES"
r.use_motion_blur = False
r.use_border = False
r.use_multiview = False
r.use_sequencer = False
r.resolution_percentage = 100
scale = (800 if args.draft else args.long_edge) / max(r.resolution_x, r.resolution_y)
r.resolution_x = round(r.resolution_x * scale)
r.resolution_y = round(r.resolution_y * scale)
scene.cycles.samples = 8 if args.draft else args.samples
scene.cycles.filter_width = 0.9
r.image_settings.file_format = "PNG"
r.image_settings.color_mode = "RGB"
r.image_settings.color_depth = "8"
args.out.mkdir(parents=True, exist_ok=True)
output = args.out.resolve() / (args.shot + ("-draft" if args.draft else "") + ".png")
r.filepath = str(output)
if "FINISHED" not in bpy.ops.render.render(write_still=True) or not output.is_file():
    raise RuntimeError("Render did not finish")
print("Cycles PNG:", output, r.resolution_x, r.resolution_y)

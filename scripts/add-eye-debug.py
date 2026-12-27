from pathlib import Path

p = Path("/tmp/mesh-avatar-studio/tools/build-layers.py")
s = p.read_text()

patches = [
    (
        "    base = fill_skin(base, eye_hole)\n",
        "    # Diagnostic: retain the Telea inpaint result without a second skin solve.\n",
    ),
    (
        "    skin_under = fill_skin(rgba, eye_hole)[..., :3]\n",
        "    cv2.imwrite(str(project / \"work/debug-eye-hole.png\"), eye_hole)\n"
        "    skin_under = fill_skin(rgba, eye_hole)[..., :3]\n"
        "    cv2.imwrite(str(project / \"work/debug-skin-under.png\"), cv2.cvtColor(skin_under, cv2.COLOR_RGB2BGR))\n",
    ),
    (
        "    base = inpaint_rgba(prefill, (remove & ~painted) | accessory_bg | eye_hole)\n"
        "    base = fill_skin(base, eye_hole)\n",
        "    base = inpaint_rgba(prefill, (remove & ~painted) | accessory_bg | eye_hole)\n"
        "    cv2.imwrite(str(project / \"work/debug-base-after-inpaint.png\"), cv2.cvtColor(base, cv2.COLOR_RGBA2BGRA))\n"
        "    # Diagnostic: retain the Telea inpaint result without a second skin solve.\n"
        "    cv2.imwrite(str(project / \"work/debug-base-after-fill-skin.png\"), cv2.cvtColor(base, cv2.COLOR_RGBA2BGRA))\n",
    ),
]

for old, new in patches:
    if old not in s:
        raise SystemExit("Eye diagnostic insertion point not found; source unchanged")
    s = s.replace(old, new, 1)

p.write_text(s)
print("Patched pipeline to skip second fill_skin and retain diagnostics")

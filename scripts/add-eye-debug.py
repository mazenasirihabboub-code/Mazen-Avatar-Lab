from pathlib import Path

p = Path("/tmp/mesh-avatar-studio/tools/build-layers.py")
s = p.read_text()

patches = [
    (
        "    skin_under = fill_skin(rgba, eye_hole)[..., :3]\n",
        "    cv2.imwrite(str(project / \"work/debug-eye-hole.png\"), eye_hole)\n"
        "    skin_under = inpaint_rgba(rgba, eye_hole)[..., :3]\n"
        "    cv2.imwrite(str(project / \"work/debug-skin-under.png\"), cv2.cvtColor(skin_under, cv2.COLOR_RGB2BGR))\n",
    ),
    (
        "            lines[part] = grown & cv2.dilate(region, np.ones((5, 5), np.uint8))\n"
        "            taken |= lines[part]\n",
        "            lines[part] = grown & cv2.dilate(region, np.ones((5, 5), np.uint8))\n"
        "            if part == \"crease\":\n"
        "                count, labels, stats, _ = cv2.connectedComponentsWithStats((lines[part] > 0).astype(np.uint8), 8)\n"
        "                areas = [int(stats[i, cv2.CC_STAT_AREA]) for i in range(1, count)]\n"
        "                keep = [i for i in range(1, count) if stats[i, cv2.CC_STAT_AREA] >= 6]\n"
        "                lines[part] = np.where(np.isin(labels, keep), 255, 0).astype(np.uint8)\n"
        "                print(f\"eye{i}_crease components: {areas}; kept areas: {[int(stats[j, cv2.CC_STAT_AREA]) for j in keep]}\")\n"
        "            taken |= lines[part]\n",
    ),
    (
        "    base = inpaint_rgba(prefill, (remove & ~painted) | accessory_bg | eye_hole)\n"
        "    base = fill_skin(base, eye_hole)\n",
        "    base = inpaint_rgba(prefill, (remove & ~painted) | accessory_bg | eye_hole)\n"
        "    cv2.imwrite(str(project / \"work/debug-base-after-inpaint.png\"), cv2.cvtColor(base, cv2.COLOR_RGBA2BGRA))\n"
        "    # Diagnostic: skip the second skin solve to preserve the inpaint result.\n"
        "    cv2.imwrite(str(project / \"work/debug-base-after-fill-skin.png\"), cv2.cvtColor(base, cv2.COLOR_RGBA2BGRA))\n",
    ),
]

for old, new in patches:
    if old not in s:
        raise SystemExit("Eye diagnostic insertion point not found; source unchanged")
    s = s.replace(old, new, 1)

p.write_text(s)
print("Patched pipeline: skip second fill_skin; remove crease components smaller than 6 pixels after growth")

# Cuts one fast multi-shot product film. Native 24 fps, hard cuts, per-segment effects, the overlay frames (from
# overlay.cjs at the same fps) on top, optional sound bed. Temp files are removed at the end.
# Usage: python3 -I compose3.py spec.json
#        python3 -I compose3.py spec.json body   -> writes <out>_body.mp4, the picture without type
#   spec = {"fps": 24, "overlay": "dir", "out": "file.mp4", "audio": "bed.wav"?, "grain": 3?, "crf": 16?,
#           "segments": [{"file": .., "ss": .., "to": ..,
#                         "crop": [x, y, w, h]?,        # punch-in on the source (source pixels)
#                         "speed": 1.5?,                # speed-up only (>1); slow-downs would duplicate frames
#                         "reverse": bool?,
#                         "punch": [amount, frames]?,   # scale punch at the head of the shot, e.g. [0.08, 6]
#                         "mirror": "h"|"v"?,           # flip
#                         "vf": "extra ffmpeg filters"? # e.g. huesaturation=hue=120:colors=c+b for a set-colour swap
#                         "kb": [z0, z1]?, "kbdur": s?, "ease": bool?  # slow steady zoom (supersampled); stops after kbdur
#                         "pre": "filters"?,            # applied to the source before the crop
#                         "pulses": [[t, amount, frames], ..]?,  # scale punches at times inside the shot (a heartbeat)
#                         "center": [cx, cy]?,          # what punch / pulses / kb zoom towards (output px, default 540,960)
#                         "tile": n?, "tileswap": bool? # the shot repeated n x n; tileswap: alternate tiles have their two
#                                                       # halves swapped (never mirror a piece: "tileflip" is kept only for the record)
#                         "xf": 0.5?,                   # soft dissolve (seconds) from the previous shot instead of a hard cut
#                         "image": "still.png", "dur": 0.5  # instead of file/ss/to: hold a still
#                        }]}
import json, os, shutil, subprocess, sys, tempfile

S = json.load(open(sys.argv[1]))
fps = S.get("fps", 24)
tmp = tempfile.mkdtemp()
parts = []
try:
    for i, g in enumerate(S["segments"]):
        vf = []
        if g.get("pre"):   # filters on the untouched source, before the crop (e.g. pad the top to lower the picture)
            vf.append(g["pre"])
        if g.get("crop"):
            x, y, w, h = g["crop"]
            vf.append(f"crop={w}:{h}:{x}:{y}")
        if g.get("reverse"):
            vf.append("reverse")
        if g.get("speed"):
            vf.append(f"setpts=PTS/{g['speed']}")
        vf += [f"fps={fps}", "scale=1080:1920:flags=lanczos", "setsar=1"]
        if g.get("mirror"):
            vf.append("hflip" if g["mirror"] == "h" else "vflip")
        cx, cy = g.get("center", [540, 960])
        # every zoom goes through zoompan, which keeps the frame size fixed and zooms about (cx, cy); the earlier
        # scale-then-crop version silently anchored the zoom at the top-left corner
        zp = lambda k: (f"zoompan=z='{k}':x='(iw-iw/zoom)*{cx}/1080':y='(ih-ih/zoom)*{cy}/1920'"
                        f":d=1:s=1080x1920:fps={fps}")
        if g.get("punch"):
            a, n = g["punch"]
            vf.append(zp(f"1+{a}*max(0,1-in/{n})"))
        if g.get("pulses"):
            terms = "+".join(f"{a}*between(in,{round(t * fps)},{round(t * fps) + nn})*(1-(in-{round(t * fps)})/{nn})"
                             for t, a, nn in g["pulses"])
            vf.append(zp(f"1+{terms}"))
        if g.get("vf"):
            vf.append(g["vf"])
        if g.get("kb"):  # slow zoom; done at 3x size and scaled down so it glides instead of ticking
            z0, z1 = g["kb"]
            total = g.get("dur") or (g["to"] - g["ss"]) / (g.get("speed") or 1)
            nfr = max(1, round(g.get("kbdur", total) * fps))      # the zoom finishes after kbdur seconds, then holds
            u = f"min(1,in/{nfr})"
            e = f"({u}*{u}*(3-2*{u}))" if g.get("ease") else u    # steady drift by default; "ease": true for a soft start and stop
            SSF = 3
            vf.append(f"scale={1080 * SSF}:{1920 * SSF}:flags=lanczos," + zp(f"{z0}+({z1}-{z0})*{e}"))
        if g.get("tile"):  # n x n copies of the shot
            n = g["tile"]; w, h = 1080 // n, 1920 // n
            cells = [(r, c) for r in range(n) for c in range(n)]
            alt = [j for j, (r, c) in enumerate(cells) if (r + c) % 2] if (g.get("tileswap") or g.get("tileflip")) else []
            std = [j for j in range(n * n) if j not in alt]
            chain = []
            if alt:
                # alternate tiles: with tileswap the two halves of the frame trade places (done at full size, a few
                # pixels inside the seam, so no sliver or colour fringe shows) - a chequer with no mirrored piece
                # both kinds of tile get a little extra wall at their sides (smeared from the edge) so no piece sits
                # hard against a tile seam or the edge of the frame
                sw = ("split[a][b];[a]crop=530:1920:550:0[r];[b]crop=530:1920:0:0[l];[r][l]hstack,"
                      "pad=iw+60:ih:30:0,fillborders=left=30:right=30:mode=smear" if g.get("tileswap") else "hflip")
                nm = "pad=iw+40:ih:20:0,fillborders=left=20:right=20:mode=smear," if g.get("tileswap") else ""
                chain.append(f"split=2[n0][s0];[s0]{sw},scale={w}:{h}:flags=lanczos,split={len(alt)}" + "".join(f"[u{j}]" for j in alt))
                chain.append(f"[n0]{nm}scale={w}:{h}:flags=lanczos,split={len(std)}" + "".join(f"[u{j}]" for j in std))
            else:
                chain.append(f"scale={w}:{h}:flags=lanczos,split={n * n}" + "".join(f"[u{j}]" for j in range(n * n)))
            chain.append("".join(f"[u{j}]" for j in range(n * n)) + f"xstack=inputs={n * n}:layout=" +
                         "|".join(f"{c * w}_{r * h}" for r, c in cells))
            vf = [",".join(vf) + "," + ";".join(chain)]
        p = f"{tmp}/p{i}.mp4"
        if g.get("image"):  # a still held for `dur` seconds (crop / punch / kb / vf all apply)
            src = ["-loop", "1", "-framerate", str(fps), "-t", str(g["dur"]), "-i", g["image"]]
        else:
            src = ["-ss", str(g["ss"]), "-to", str(g["to"]), "-i", g["file"]]
        subprocess.run(["ffmpeg", "-v", "error", "-y"] + src + [
                        "-vf", ",".join(vf), "-an", "-c:v", "libx264", "-crf", "12", "-preset", "medium",
                        "-pix_fmt", "yuv420p", "-r", str(fps), p], check=True)
        parts.append(p)
    # Segments join with hard cuts unless a segment carries "xf": seconds of soft dissolve from the shot before it.
    blocks = []                                   # [[xf, [parts]], ...]; parts inside a block are hard-cut together
    for g, p in zip(S["segments"], parts):
        if not blocks or g.get("xf"):
            blocks.append([g.get("xf", 0), [p]])
        else:
            blocks[-1][1].append(p)
    bfiles = []
    for k, (xf, ps) in enumerate(blocks):
        lst = f"{tmp}/list{k}.txt"
        open(lst, "w").write("".join(f"file '{p}'\n" for p in ps))
        bf = f"{tmp}/block{k}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", bf], check=True)
        bfiles.append(bf)
    body = f"{tmp}/body.mp4"
    if len(bfiles) == 1:
        body = bfiles[0]
    else:
        def frames(f):
            return int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                                       "stream=nb_read_frames", "-of", "csv=p=0", f], capture_output=True, text=True, check=True).stdout.strip())
        cmdx, fcx, at, starts = ["ffmpeg", "-v", "error", "-y"], [], 0.0, [0.0]
        for f in bfiles:
            cmdx += ["-i", f]
        at = frames(bfiles[0]) / fps
        for k in range(1, len(bfiles)):
            xf = blocks[k][0]
            off = at - xf
            starts.append(round(off, 3))
            fcx.append(f"[{'0:v' if k == 1 else f'x{k - 1}'}][{k}:v]xfade=transition=fade:duration={xf}:offset={off:.4f}[x{k}]")
            at = off + frames(bfiles[k]) / fps
        subprocess.run(cmdx + ["-filter_complex", ";".join(fcx), "-map", f"[x{len(bfiles) - 1}]", "-r", str(fps), "-c:v", "libx264",
                               "-crf", "10", "-preset", "medium", "-pix_fmt", "yuv420p", body], check=True)
        print("shot starts (s):", starts, "length:", round(at, 3))
    if len(sys.argv) > 2 and sys.argv[2] == "body":   # picture only, for measuring before the type is drawn
        shutil.copy(body, S["out"].replace(".mp4", "_body.mp4"))
        print(S["out"].replace(".mp4", "_body.mp4"))
        sys.exit(0)
    # every overlay frame must be RGBA: a fully opaque or fully empty screenshot can be saved in another pixel layout,
    # and a change of layout mid-sequence makes ffmpeg drop one frame and show the next twice
    from PIL import Image
    for fn in sorted(os.listdir(S["overlay"])):
        if fn.endswith(".png"):
            fp = os.path.join(S["overlay"], fn)
            im = Image.open(fp)
            if im.mode != "RGBA":
                im.convert("RGBA").save(fp)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", body, "-framerate", str(fps), "-i", os.path.join(S["overlay"], "%04d.png")]
    # "grain": fine moving grain under the type, so stills and moving takes share one living texture
    gr = f"noise=c0s={S['grain']}:c0f=t+u," if S.get("grain") else ""
    fc = f"[0:v]{gr}null[b];[b][1:v]overlay=0:0:shortest=1,format=yuv420p[o]"
    maps = ["-map", "[o]"]
    if S.get("audio"):
        cmd += ["-i", S["audio"]]
        maps += ["-map", "2:a", "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-filter_complex", fc] + maps + ["-r", str(fps), "-c:v", "libx264", "-crf", str(S.get("crf", 16)), "-preset", "slow",
                                             "-pix_fmt", "yuv420p", "-movflags", "+faststart", S["out"]]
    subprocess.run(cmd, check=True)
    print(S["out"])
finally:
    shutil.rmtree(tmp, ignore_errors=True)

#!/bin/bash
# 用法：bash run_tinyasr.sh  （需先编译 tinyasr 的 zh_batch 示例，并解压 zh.tzf / silero_vad.onnx）
B=tinyasr/target/release/examples/zh_batch
W=$(python3 -c "import json;print(' '.join('wav/'+c['file'] for c in json.load(open('cases.json'))))")
for cfg in "2 4" "2 1" "1 4"; do
  set -- $cfg
  python3 - "$B" "$1" "$2" $W <<'P'
import subprocess,sys,resource,time
B,th,beam=sys.argv[1:4]; files=sys.argv[4:]
t=time.time()
r=subprocess.run([B,'m/zh.tzf','m/silero_vad.onnx',th,beam]+files,capture_output=True,text=True)
wall=time.time()-t
open(f'out/tinyasr_t{th}_b{beam}.tsv','w').write(r.stdout)
print(f'threads={th} beam={beam} wall={wall:.1f}s maxrss_MB={resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1024:.0f}', r.stderr.strip())
P
done

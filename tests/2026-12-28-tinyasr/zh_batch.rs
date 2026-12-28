// 批量转写 16kHz 单声道 16-bit wav：zh_batch zh.tzf silero_vad.onnx 线程数 beam a.wav b.wav ...
use std::time::Instant;
use tinyasr::{Models, Transcription};
fn read_wav(p: &str) -> Vec<f32> {
    let b = std::fs::read(p).unwrap();
    let mut i = 12;
    while i + 8 <= b.len() {
        let id = &b[i..i + 4];
        let sz = u32::from_le_bytes(b[i + 4..i + 8].try_into().unwrap()) as usize;
        if id == b"data" {
            let end = (i + 8 + sz).min(b.len());
            return b[i + 8..end].chunks_exact(2).map(|c| i16::from_le_bytes([c[0], c[1]]) as f32 / 32768.0).collect();
        }
        i += 8 + sz;
    }
    panic!("no data chunk")
}
fn main() {
    let a: Vec<String> = std::env::args().collect();
    let t0 = Instant::now();
    let mut m = Models::load_file(&a[1], &a[2]).unwrap();
    let threads: usize = a[3].parse().unwrap();
    let beam: usize = a[4].parse().unwrap();
    m.set_threads(threads);
    eprintln!("LOAD_SEC {:.3}", t0.elapsed().as_secs_f64());
    for p in &a[5..] {
        let pcm = read_wav(p);
        let t = Instant::now();
        let mut tr = Transcription::new(&m, "zh", beam).unwrap();
        tr.push(&pcm);
        tr.finish();
        let mut s = String::new();
        for w in tr { for x in w { s.push_str(&x.text); } }
        let el = t.elapsed().as_secs_f64();
        println!("{}\t{:.3}\t{:.3}\t{}", p.rsplit('/').next().unwrap(), pcm.len() as f64 / 16000.0, el, s);
    }
}

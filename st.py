import sherpa_onnx as so,numpy as np,soundfile as sf
b="tts/x_st/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/"
V=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=b+"duration_predictor.int8.onnx",text_encoder=b+"text_encoder.int8.onnx",vector_estimator=b+"vector_estimator.int8.onnx",vocoder=b+"vocoder.int8.onnx",tts_json=b+"tts.json",unicode_indexer=b+"unicode_indexer.bin",voice_style=b+"voice.bin"),num_threads=2)))
def say(t,sid,speed=1.,steps=12):
    g=so.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps;g.extra={"lang":"de"}
    r=V.generate(t,g);return np.array(r.samples,dtype=np.float32),r.sample_rate

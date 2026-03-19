<template>
  <div class="contert">
    <button  @click="play">开始合成</button>
    <button @click="pause">停止播放</button>
  </div>
</template>
<script>
import TtsRecorder from "./js/audio.js";
const ttsRecorder = new TtsRecorder();
export default {
    data() {
    return {
      text: "欢迎回家",
    };
  },
    methods: {
        play(){
          console.log(ttsRecorder)
           //要合成的文本
          ttsRecorder.setParams({
          // 文本内容
          text: this.text,
          // 角色
           voiceName: 'x4_lingxiaoshan_casualnews',
          // 语速
          speed: 55,
          // 音量
          voice: 70,
          });
          ttsRecorder.start();
       },
        pause(){
          ttsRecorder.stop();
       }
    }
}
</script>
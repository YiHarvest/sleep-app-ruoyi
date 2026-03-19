<template>
  <div id="app">
    <commonHead></commonHead>
    <router-view />
    <audio muted controls autoplay  ref="audio" class="aud" v-show="false">
      <source :src="mp3url" 
              />
    </audio>
  </div>
</template>

<script>
import ThemePicker from "@/components/ThemePicker";
import commonHead from './layout/components/head.vue'
import TtsRecorder from "./views/error/js/audio.js";
const ttsRecorder = new TtsRecorder();
export default {
  name: "App",
  components: { ThemePicker,commonHead },
    metaInfo() {
        return {
            title: this.$store.state.settings.dynamicTitle && this.$store.state.settings.title,
            titleTemplate: title => {
                return title ? `${title} - ${process.env.VUE_APP_TITLE}` : process.env.VUE_APP_TITLE
            },
        }
    },
    data() {
      return {
        mp3url:''
      }
    },
    mounted() {
      // if(location.hash!='#/bedroom1'&&location.hash!='#/sleeptherapy'&&location.hash!='#/Insomniatherapy'){
      //   this.getwebSocket()
      // }
      // this.play('欢迎回家')
                // let music1 = new Audio(); //建立一个music1对象
                // music1 = require("./welcome.mp3");//通过require引入音频
                // this.$refs.audio.src = music1;//此处的audio为代码ref="audio"中的audio
                // this.$refs.audio.play();//play()为播放函数
      // this.initSpeak('欢迎回家')
    },
  methods:{
    getwebSocket(){
      var _this = this;
      var ws = new WebSocket("ws://124.222.15.162:8088/ws?user=xuanguan");

      // 连接成功时触发
      ws.onopen = function(item) {
        
        console.log("链接成功");
      };
      // 连接失败时触发
      ws.onerror = function() {

      };
      // 发送数据
      // ws.send(); // 向服务端发送请求

      // 接收消息时触发
      ws.onmessage = function(MessagEvent) {
        
        if(MessagEvent&&MessagEvent.data){
            let msg  = JSON.parse(MessagEvent.data)
            if(msg.type=='1'){
                let music1 = new Audio(); //建立一个music1对象
                music1 = require("./welcome.mp3");//通过require引入音频
                _this.$refs.audio.src = music1;//此处的audio为代码ref="audio"中的audio
                _this.$refs.audio.play();//play()为播放函数
              _this.play('欢迎回家')
            }
          }
         
      };
      // 连接关闭的回调函数
      ws.onclose = function() {};
    },
    getVolice(){

    },
    play(message){
          console.log(message)
           //要合成的文本
          ttsRecorder.setParams({
          // 文本内容
          text: message,
          // 角色
           voiceName: 'x4_lingxiaoshan_casualnews',
          // 语速
          speed: 55,
          // 音量
          voice: 70,
          });
          ttsRecorder.start();
       },
    initSpeak(message) {
      this.synth = window.speechSynthesis; // 启用文本
      const msg = new SpeechSynthesisUtterance();
      msg.text = message;
      msg.lang = "zh-CN"; // 使用的语言:中文
      msg.volume = 5; // 声音音量：1
      msg.rate = 1.4; // 语速：1
      msg.pitch = 1.8; // 音高：1
      this.synth.speak(msg); // 播放
    },
  }
};
</script>
<style scoped>
#app{
  overflow: hidden;
  position: relative;
}
#app .theme-picker {
  display: none;
}
</style>

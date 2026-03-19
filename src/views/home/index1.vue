<template>
  <section class="main-container1">
    <section class="container" >
      <home></home>
    </section>

  </section>
</template>

<script>
import home from './home/index.vue'
import TtsRecorder from "../../views/error/js/audio.js";
const ttsRecorder = new TtsRecorder();
export default {
  name: "",
  components: { home },
  data() {
    return {
      theme: 'home',

    };
  },
  mounted() { 
    this.getwebSocket()
  },
  methods: {
    getwebSocket(){
      var _this = this;
      var ws = new WebSocket("ws://124.222.15.162:8080/ws/xuanguan");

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
            if(msg=='1'){
              _this.play('欢迎回家')
            }
          }
         
      };
      // 连接关闭的回调函数
      ws.onclose = function() {};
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
  },
};
</script>

<style lang="scss" scoped>
.active {
  background: url('~@/assets/home/homeActive.png')no-repeat !important;
  background-size: 100% 100% !important;
}

.main-container1 {
  width: 100%;
  height: 100%;
  position: relative;

  .container {
    width: 100%;
    height: 100%;
    background: url('~@/assets/home/bg.png') no-repeat;
    background-size: 100% 100%;
  }

  .bottomnav {
    width: 100%;
    height: 10%;
    margin-top: .9%;
    display: flex;
    justify-content: center;
    align-items: center;
    position: absolute;
    bottom: .5%;

    .leftNav {
      width: 10%;
      height: 70%;
      background: url('~@/assets/home/navleft.png') no-repeat;
      background-size: 100% 100%;
      cursor: pointer;
      display: flex;
      justify-content: center;
      align-items: center;
      position: relative;
      color: #AFDFF2;
      font-size: 2em
    }

    .commonNav {
      width: 10%;
      height: 70%;
      background: url('~@/assets/home/commonnav.png') no-repeat;
      background-size: 100% 100%;
      margin-left: 1.5%;
      cursor: pointer;
      display: flex;
      justify-content: center;
      align-items: center;
      color: #AFDFF2;
      font-size: 2em
    }

    .rightNav {
      width: 10%;
      height: 70%;
      background: url('~@/assets/home/navright.png') no-repeat;
      background-size: 100% 100%;
      cursor: pointer;
      margin-left: 1.5%;
      display: flex;
      justify-content: center;
      align-items: center;
      color: #AFDFF2;
      font-size: 2em
    }
  }
}</style>

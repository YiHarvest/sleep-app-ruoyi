<template>
  <section class="container" @click="jumpDevice">
    <div class="guoketitle">
     <img src="~@/assets/portal/guoke.png" >
     <!-- <img src="~@/assets/portal/guoke.png" style="cursor:pointer" @click="lunbo"> -->
    </div>
    <div style="width:100%;height:83%;display:flex;align-items:center;justify-content: center;">
       <img src="~@/assets/portal/4444.png" style="width:auto;height:70%;cursor: pointer;" @click="jump('home1')">
       <img src="~@/assets/portal/1111.png" style="width:auto;height:70%;margin-left:3%;cursor: pointer;" @click="jump('school')">
       <img src="~@/assets/portal/2222.png" style="width:auto;height:70%;margin-left:3%;cursor: pointer;" @click="jump('elderlyCare?back=1')">
       <img src="~@/assets/portal/3333.png" style="width:auto;height:70%;cursor: pointer;margin-left:3%;"  @click="jump('intelligenceClass?back=1')">
   </div>

  </section>
</template>

<script>
 import TtsRecorder from "../views/error/js/audio.js";
 const ttsRecorder = new TtsRecorder();
export default {
   name: '',
   data() {
       return {
           lb:false,
           count:null
       }
   },
   mounted() {
    this.getwebSocket()
    //  if(!this.$route.query.path){
    //   setTimeout(()=>{
    //     if(this.$route.path=='/index'){
    //       this.$router.push('/home1?auto=1')
    //     }
    //   },10000)
    //  }
    //  if(this.$route.query.path=='home'){
    //     setTimeout(()=>{
    //       if(this.$route.path=='/index'){
    //         this.$router.push('/school?auto=1')
    //       }
    //     },10000)
    //  }
    //  if(this.$route.query.path=='school'){
    //     setTimeout(()=>{
    //       if(this.$route.path=='/index'){
    //         this.$router.push('/elderlyCare?back=1&&auto=1')
    //       }
    //     },10000)
    //  }
    //  if(this.$route.query.path=='elderlyCare'){
    //     setTimeout(()=>{
    //       if(this.$route.path=='/index'){
    //         this.$router.push('/intelligenceClass?back=1&&auto=1')
    //       }
    //     },10000)
    //  }
    this.count = +sessionStorage.getItem('count')
    if(this.count==null){
      sessionStorage.setItem('count',0)
    }
    if(this.count<=100){
      let num = this.count + 1
      sessionStorage.setItem('count',num)
    }
    // ------------------------------------ //
    this.lb = sessionStorage.getItem('lb')
    if(this.lb=='true'){
      setTimeout(()=>{
            if(this.$route.path=='/index'){
              if(this.lb&&this.lb=='true'){
                if(this.count<=18){
                  this.$router.push('/home1?auto=1')
                }else{
                  // console.log(window.location)
                  sessionStorage.setItem('count',0)
                  window.location.reload();
                }
              }
            }
       },10000)
    }
   },
   methods: {
     jump(item){
       this.$router.push(`/${item}`)
     },
     jumpDevice(){
      this.$router.push('/home1')
     },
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
     lunbo(){
        this.lb = sessionStorage.getItem('lb')
        if(this.lb==null||this.lb=='false'){
          this.$confirm('是否打开自动轮播?', '提示', {
            confirmButtonText: '确定',
            cancelButtonText: '取消',
            type: 'warning'
          }).then(() => {
            this.$message({
              type: 'success',
              message: '打开成功!'
            });
              sessionStorage.setItem('lb',true)
              this.lb = 'true'
              setTimeout(()=>{
                  if(this.$route.path=='/index'){
                    if(this.lb&&this.lb=='true'){
                      this.$router.push('/home1?auto=1')
                    }
                  }
                },10000)
          }).catch(() => {
            this.$message({
              type: 'info',
              message: '已取消操作'
            });          
          });
       }else{
        this.$confirm('是否关闭自动轮播?', '提示', {
            confirmButtonText: '确定',
            cancelButtonText: '取消',
            type: 'warning'
          }).then(() => {
            this.$message({
              type: 'success',
              message: '关闭成功!'
            });
            sessionStorage.setItem('lb',false)
            this.lb = 'false'
          }).catch(() => {
            this.$message({
              type: 'info',
              message: '已取消操作'
            });          
          });
       }
     }
   },
}
</script>
<style lang="scss" scoped>
.container{
 background: url('~@/assets/portal/background.png')no-repeat;
 width:100%;
 height:100%;
 background-size:100% 100%;
 overflow: hidden;
 position: relative;
 .guoketitle{
   display:flex;
   justify-content: center;
   align-items: center;
   margin-top:5%
 }

}
@media screen and (min-width: 2500px){
 

 .container{
     zoom: 1.5 !important;
   }
}
</style>

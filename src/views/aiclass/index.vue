<template>
  <section class="container111">
    <div class="leftrange">
      <img src="~@/assets/home/backhome.png" style="cursor:pointer;position:relative;z-index:999" @click="backhome" v-if="$route.query.back=='1'">
    </div>
    <div class="header">
      <img
        src="~@/assets/school/ai2.png"
        style="cursor:pointer;position:relative;z-index:99;width:100%;height:auto"
      />
    </div>
    <div class="centercontainer">
      <div class="leftbox">
        <chat ref="chat"></chat>
      </div>
      <div class="rightbox">
        <div class="topbox" ref="aaa">
          <div
            style="width:90%;height:80%;display:flex;justify-content: center;align-items: center;overflow: hidden;"
          >
            <video
              ref="videoPlayer"
              id="videoPlayer"
              class="video"
              width="100%;"
              autoplay
              loop
              muted
              src="../videoplay.mp4"
            ></video>
          </div>
        </div>
        <div style="width:100%;height:8%;border:1px solid #4381B4;margin-top:2%;display:flex;align-items: center;">
          <span style="margin:0 20px;font-size:1.6em;color:#fff;cursor: pointer;" @click="yystop">暂停语音</span>
          <span style="margin:0 20px;font-size:1.6em;color:#fff;cursor: pointer;" @click="yyjx">继续播放语音</span>
        </div>
        <div class="bottombox">
          <div class="commontitle">
            <img
              src="~@/assets/bedroom/commonicon.png"
              style="width:6%;height:auto"
            />
            <img
              src="~@/assets/school/juese.png"
              style="width:22%;height:auto;margin-left:2%;"
            />
          </div>
          <div style="margin-top:-2%;">
            <img
              src="~@/assets/school/line.png"
              style="width:60%;height:auto;margin-left:1%;"
            />
          </div>
          <div
            style="width:100%;height:70%;display:flex;justify-content: center;align-items: center;margin-top:-3%"
          >
            <!-- <img
              src="~@/assets/school/aiyisheng2.png"
              style="width:20%;height:auto;margin-left:1%;"
            />
            <img
              src="~@/assets/school/aizhushou.png"
              style="width:20%;height:auto;margin-left:20%;"
            /> -->
            <!-- <img
              src="~@/assets/school/aiyisheng.png"
              style="width:30%;height:auto;margin-left:1%;"
            /> -->
            <img
              src="~@/assets/school/ai3.png"
              style="width:30%;height:auto;margin-left:0%;cursor:pointer"
              @click="reseTcd"
            /> 
          </div>
        </div>
      </div>
    </div>
    <div class="bottomcontainer">
      <div class="bottomLeft">
        <div style="width:100%;height:30%;">
          <img
            src="~@/assets/bedroom/jcsbtitle.png"
            style="width:33%;height:auto;margin-left:2%;margin-top:1%;"
          />
        </div>
        <div
          style="width:100%;height:63%;display:flex;justify-content: center;align-items: center;"
        >
        <div class="smallbox0">
          <div class="headbox">
              <img src="~@/assets/bedroom/twicon.png" alt="" />
              <div style="font-size:1.9em;color:#fff;margin-left:3%;">
                体温
              </div>
            </div>
            <div class="bottombox">
              <!-- <div
                style="font-size:4em"
                class="boxText1"
                v-if="!userinfo.Heart"
              >
                36.7
              </div> -->
              <div style="font-size:3em" class="boxText1" >
                {{ device.tw }}
              </div>
              <div
                class="boxText2"
                style="font-size:1.8em;margin-left:3%;font-family:'yahei' !important"
              >
                ℃
              </div>
            </div>
          </div>
          <div class="smallbox0" style="margin-left:3%;">
            <div class="headbox">
              <img src="~@/assets/bedroom/mb.png" alt="" />
              <div style="font-size:1.9em;color:#fff;margin-left:3%;">
                脉搏
              </div>
            </div>
            <div class="bottombox">
                  <div style="font-size:4em" class="boxText1">
                    {{ device.mb }}
                  </div>
                  <div
                  class="boxText2"
                    style="font-size:1.8em;margin-left:3%;font-family:'yahei' !important"
                  >
                    次/分
                  </div>
            </div>
            <!-- <div class="headbox">
                  <img src="~@/assets/bedroom/hxlicon.png" alt="" />
                  <div style="font-size:1.6em;color:#fff;margin-left:3%;">
                    呼吸率/分
                  </div>
                </div>
                <div class="bottombox">
                  <div style="font-size:4em" class="boxText1">0</div>
                  <div
                  class="boxText2"
                    style="font-size:1.8em;margin-left:3%;font-family;:'yahei' !important"
                  >
                    次
                  </div>
                </div> -->
          </div>
          <div class="smallbox0"  style="margin-left:3%;width:24%">
            <div class="headbox">
                  <img src="~@/assets/bedroom/xyicon.png" alt="">
                  <div style="font-size:1.9em;color:#fff;margin-left:3%;">血压</div>
                </div>
                <div class="bottombox">
                  <div style="font-size:2.8em">{{ device.xy1 }}/{{ device.xy2 }}</div>
                  <div style="font-size:1.8em;margin-left:3%;font-family:'yahei' !important">mmHg</div>
                </div>
          </div>
          <div class="smallbox0" style="margin-left:3%;">
            <div class="headbox">
                  <img src="~@/assets/bedroom/l6icon.png" alt="" />
                  <div style="font-size:1.7em;color:#fff;margin-left:3%;">
                    血氧浓度                  </div>
                </div>
                <div class="bottombox">
                  <div style="font-size:4em" class="boxText1">
                    {{ device.xy }}
                  </div>
                  <div
                  class="boxText2"
                    style="font-size:1.8em;margin-left:3%;font-family;:'yahei' !important"
                  >
                  %
                  </div>
                </div>
          </div>
      </div>
      </div>
      <div class="bottomcenter">
        <div style="width:100%;height:30%;">
          <img
            src="~@/assets/bedroom/fjcltitle.png"
            style="width:55%;height:auto;margin-left:2%;margin-top:1%;"
          />
        </div>
        <div
          style="width:100%;height:60%;display:flex;justify-content: center;align-items: center;  
}"
        >
          <div class="smallbox" style="display: flex;justify-content: center;align-items: center;">
            <div class="smalldiv">
                <div class="lcenterbox">
                  <div style="font-size:2em;color:#fff" class="boxText">人员活动状态</div>
                </div>
                <div class="btmbox">
                  <div
                    style="color:#29DBE1;font-size:2.7em;display: flex;justify-content: center;align-items: center;"
                    v-if="cbwifi[0].value == 'presence'"
                    class="boxText1"
                  >
                    有人
                  </div>
                  <div
                    style="color:#29DBE1;font-size:2.7em;display: flex;justify-content: center;align-items: center;"
                    v-if="cbwifi[0].value != 'presence'"
                    class="boxText1"
                  >
                    无人
                  </div>
                </div>
              </div>
          </div>
          <div class="smallbox" style="margin-left:3%;display:flex;justify-content: center;align-items: center;flex-direction: column;">
            <div class="lcenterbox" style="margin-top:6%">
                  <div style="font-size:2em;color:#fff" class="boxText">人员活跃度</div>
                </div>
                <div class="btmbox">
                  <div style="color:#29DBE1;font-size:3.3em" class="boxText1">
                    {{ cbwifi[8].value }}
                  </div>
              </div>
          </div>
        </div>
      </div>
      <div class="bottomright">
        <div style="width:100%;height:30%;">
          <img
            src="~@/assets/bedroom/aaa.png"
            style="width:38%;height:auto;margin-left:2%;margin-top:1%;"
          />
        </div>
        <div
          style="width:100%;height:60%;display:flex;justify-content: center;align-items: center;"
        >
        <div class="smallbox" >
          <div class="headbox">
                  <img src="~@/assets/bedroom/bedicon.png" alt="" />
                  <div style="font-size:1.9em;color:#fff;margin-left:3%;">
                    睡眠时间
                  </div>
                </div>
                <div class="bottombox">
                  <div style="font-size:4em" class="boxText1">7.5</div>
                  <div
                  class="boxText2"
                    style="font-size:1.8em;margin-left:3%;font-family;:'yahei' !important"
                  >
                    小时
                  </div>
                </div>
          </div>
          <div class="smallbox" style="margin-left:3%;">
            <div class="headbox">
                  <img src="~@/assets/bedroom/hxlicon.png" alt="" />
                  <div style="font-size:1.9em;color:#fff;margin-left:3%;">
                    平均呼吸
                  </div>
                </div>
                <div class="bottombox">
                  <div style="font-size:4em" class="boxText1">16</div>
                  <div
                  class="boxText2"
                    style="font-size:1.8em;margin-left:3%;font-family;:'yahei' !important"
                  >
                    次/分
                  </div>
                </div>
          </div>
      </div>
      </div>
    </div>
  </section>
</template>

<script>

import chat from "./chat.vue";
import Speech from "speak-tts";
import {getDeviceDtl} from '@/api/login'
export default {
  name: "",
  data() {
    return {
      //  postUrl: 'https://test-chat-faisolcnaw.ap-northeast-1.fcapp.run/chat',
      postUrl: "http://124.222.15.162:8080/chat",
      tableData: [
        "复习第一章所学梳理重难点，易错点；",
        "系统总结我们身边的学习物质，夯实知识要点；",
        "复习第一章所学梳理重难点，易错点；",
      ],
      divHeight: 0,
      device:{
        tw:36.7,
        mb:72,
        xy1:76,
        xy2:112,
        xy:98
      },
      userinfo: {
        Dbp: 0,
        Heart: 0,
        Spo2: 0,
        Sys: 0,
      },
      cbwifi: [
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
      ],
    };
  },
  components: {
    chat,
  },
  watch: {},
  mounted() {
    this.getData();
    this.timer1 = setInterval(() => {
      this.getData();
    }, 1000);
    this.getwebSocket();
    this.divHeight = window.getComputedStyle(this.$refs.aaa).width;
    setTimeout(()=>{
      if(this.$route.path=='/elderlyCare'&&this.$route.query.auto=='1'){
        this.$router.push('/index?path=elderlyCare')
      }
    },10000)
  },
  beforeDestroy() {},
  methods: {
    async getData() {
      let deviceid;
      if(this.$route.query.back=='1'){
        deviceid = '6c7fb2958b1f28c16ccyyz'
      }else{
        deviceid = '6c61fcf54cefbdbc5akbez'
      }
      getDeviceDtl(deviceid).then((res) => {
          this.cbwifi = res
        });
    },
    yystop(){
      this.$refs.chat.yystop()
    },
    yyjx(){
      this.$refs.chat.yyjx()
    },
    reseTcd(){
      this.device = {
        tw:Math.floor(Math.random() * (38 - 37) + 37),
        mb:Math.floor(Math.random() * (83 - 78) + 78),
        xy1:Math.floor(Math.random() * (86 - 76) + 76),
        xy2:Math.floor(Math.random() * (116 - 112) + 112),
        xy:Math.floor(Math.random() * (100 - 98) + 98)
      }
      this.$refs.chat.getMsg(this.device)
      
    },
    backhome(){
      this.$router.push('/index')
    },
    getwebSocket() {
      var _this = this;
      var ws = new WebSocket("ws://124.222.15.162:8088/ws");

      // 连接成功时触发
      ws.onopen = function(item) {
        // console.log(item)
        console.log("链接成功");
      };
      // 连接失败时触发
      ws.onerror = function() {
        console.log("链接失败");
      };
      // 发送数据
      // ws.send(); // 向服务端发送请求

      // 接收消息时触发
      ws.onmessage = function(MessagEvent) {
        if (MessagEvent && MessagEvent.data) {
          let msg = JSON.parse(MessagEvent.data);
          _this.userinfo = msg;
        }
        // if(msg.presenceTargetType){
        //   console.log(msg)
        // }
      };
      // 连接关闭的回调函数
      ws.onclose = function() {};
    },
  },
};
</script>

<style lang="scss" scoped>
* {
  font-family: "思源黑体" !important;
}
.container111 {
  width: 100%;
  height: 100%;
  background: url("~@/assets/bedroom/bedroomBgc.png") no-repeat;
  background-size: 100% 100%;
  overflow: hidden;
  position: relative;
  font-size:14px;
  .header {
    width: 100%;
    height: 11%;
    position: relative;
  }
  .centercontainer {
    width: 100%;
    height: 63%;
    margin-top: 1%;
    display: flex;
    .leftbox {
      height: 100%;
      width: 75%;
      border: 1px solid #36a0da;
      margin-left: 1%;
      background: rgba(27, 77, 131, 0.5);
    }
    .rightbox {
      width: 22%;
      height: 100%;
      margin-left: 1%;
      .topbox {
        width: 100%;
        height: 45%;
        background: url("~@/assets/school/righttop.png") no-repeat;
        background-size: 100% 100%;
        margin-top: -1.4%;
        display: flex;
        justify-content: center;
        align-items: center;
        overflow: hidden;
      }
      .bottombox {
        width: 100%;
        height: 45%;
        background: url("~@/assets/school/rightbottom.png") no-repeat;
        margin-top: 2%;
        background-size: 100% 100%;
      }
    }
  }
  .bottomcontainer {
    width: 100%;
    height: 20%;
    margin-top: 1%;
    padding: 0 1%;
    display: flex;
    .bottomLeft {
      width: 45%;
      height: 100%;
      background: rgba(248, 248, 248, 0.2);
    }
    .bottomcenter {
      margin-left: 1%;
      width: 26%;
      height: 100%;
      background: rgba(248, 248, 248, 0.2);
    }
    .bottomright {
      margin-left: 1%;
      width: 27%;
      height: 100%;
      background: rgba(248, 248, 248, 0.2);
    }
  }
}
.commontitle {
  width: 100%;
  height: 20%;
  display: flex;
  align-items: center;
  padding-left: 5%;
  position: relative;
  top: 1.5%;
}
.smallbox {
  width: 42%;
  height: 90%;
  background: rgba(0, 0, 0, 0.3);
  border-radius: 4px;
  color: #fff;

  .headbox {
    width: 100%;
    height: 45%;
    padding-left: 5%;
    display: flex;
    align-items: center;
  }

  .bottombox {
    width: 100%;
    height: 55%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-top:-3%;
  }
}
.smallbox0 {
  width: 20%;
  height: 90%;
  background: rgba(0, 0, 0, 0.3);
  border-radius: 4px;
  color: #fff;

  .headbox {
    width: 100%;
    height: 45%;
    padding-left: 5%;
    display: flex;
    align-items: center;
  }

  .bottombox {
    width: 100%;
    height: 55%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-top:-3%;
  }
}
.leftrange {
  height: 100%;
  position: absolute;
  left: 1%;
  top: 2%;
  color: #75deef;
  font-size: 28px;
}
@media screen and (min-width: 2500px){
	

	.smallbox0 .headbox,.boxText,.smallbox .headbox{
     zoom: 1.5 !important;
    }
    
}
</style>

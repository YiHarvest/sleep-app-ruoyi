<template>
  <section class="main-container2" @click="jumphome">
    <div class="header">
      <div class="leftrange">
        <img
          src="~@/assets/home/backhome.png"
          style="
            cursor: pointer;
            position: relative;
            z-index: 999;
            width: 48%;
            height: auto;
          "
          @click="backhome"
        />
        <img
          src="~@/assets/home/back.png"
          style="
            cursor: pointer;
            position: relative;
            z-index: 999;
            width: 48%;
            height: auto;
          "
          @click="history"
        />
      </div>
      <div class="header-title1">上下层空气交替消毒设备（神灯）</div>
      <div class="selectRange" style="color:#fff;font-size:1.3em;right:5%;">
        <!-- <iframe
          scrolling="no"
          src="https://tianqiapi.com/api.php?style=ty&skin=pitaya&city=温州&color=63C5DA&fontsize=30"
          frameborder="0"
          width="220"
          height="75"
          allowtransparency="true"
        ></iframe> -->
        
        <div>室外湿度:{{weathy.humidity  }}%</div>
        <div>室外温度:{{weathy.temp }}℃</div>
      </div>
    </div>
    <div class="centerinfo">
      <div class="commonBox">
        <img src="~@/assets/device/dy.png" style="width: 20%; height: auto" />
        <div class="commonText">
          <div>电源状态</div>
          <div style="font-weight: 600">开 启</div>
        </div>
      </div>
      <img src="~@/assets/device/line.png" />
      <div class="commonBox">
        <img src="~@/assets/device/wifi.png" style="width: 20%; height: auto" />
        <div class="commonText">
          <div>WIFI状态</div>
          <div style="font-weight: 600">已 连 接</div>
        </div>
      </div>
      <img src="~@/assets/device/line.png" />
      <div
        class="commonBox"
        v-if="!devicestatus[0].value && !devicestatus[15].value"
      >
        <img
          src="~@/assets/device/sxguan.png"
          style="width: 16%; height: auto; position: relative; top: 3%"
        />
        <div class="commonText">
          <div>运行模式</div>
          <div style="font-weight: 600">未开启</div>
        </div>
      </div>
      <div
        class="commonBox"
        v-if="devicestatus[0].value && !devicestatus[15].value"
      >
        <img
          src="~@/assets/device/shangkai.png"
          style="width: 16%; height: auto; position: relative; top: 3%"
        />
        <div class="commonText">
          <div>运行模式</div>
          <div style="font-weight: 600">上层开启</div>
        </div>
      </div>
      <div
        class="commonBox"
        v-if="!devicestatus[0].value && devicestatus[15].value"
      >
        <img
          src="~@/assets/device/xiakai.png"
          style="width: 16%; height: auto; position: relative; top: 3%"
        />
        <div class="commonText">
          <div>运行模式</div>
          <div style="font-weight: 600">下层开启</div>
        </div>
      </div>
      <div
        class="commonBox"
        v-if="devicestatus[0].value && devicestatus[15].value"
      >
        <img
          src="~@/assets/device/sxkai.png"
          style="width: 16%; height: auto; position: relative; top: 3%"
        />
        <div class="commonText">
          <div>运行模式</div>
          <div style="font-weight: 600">上下层开启</div>
        </div>
      </div>
      <img src="~@/assets/device/line.png" />
      <div class="commonBox" v-if="cbwifi[0].value == 'presence'">
        <img src="~@/assets/device/cgq.png" style="width: 20%; height: auto" />
        <div class="commonText">
          <div>人体传感器</div>
          <div style="font-weight: 600">有 人</div>
        </div>
      </div>
      <div class="commonBox" v-if="cbwifi[0].value != 'presence'">
        <img src="~@/assets/device/cgq0.png" style="width: 20%; height: auto" />
        <div class="commonText">
          <div>人体传感器</div>
          <div style="font-weight: 600">无 人</div>
        </div>
      </div>
      <img src="~@/assets/device/line.png" />
      <div class="commonBox">
        <img
          src="~@/assets/device/shuye.png"
          style="width: 20%; height: auto"
        />
        <div class="commonText">
          <div>环境传感器</div>
          <div style="font-weight: 600">开 启</div>
        </div>
      </div>
    </div>
    <div class="bottom">
      <div class="leftbtm">
        <div class="topbox" style="top: -5%">
          <img
            src="~@/assets/home/devicebottom.png"
            style="height: 50%; width: auto"
          />
          <div
            style="
              color: #fff;
              font-size: 1.6em;
              margin-left: 1.5%;
              letter-spacing: 2px;
            "
          >
            室内环境参数
          </div>
          <img
            src="~@/assets/home/imgxx.png"
            style="margin-top: 2%; margin-left: 2%"
          />
        </div>
        <div
          style="
            margin-top: -6%;
            padding: 0 3%;
            width: 100%;
            height: 83%;
            display: flex;
            flex-wrap: wrap;
          "
        >
          <div class="commonGray">
            <div class="center">
              <div class="leftimgage">
                <img src="~@/assets/device/PM2.5.png" style="width: 100%" />
              </div>
              <div class="righttext">
                <div>PM2.5</div>
                <div style="display: flex;font-weight: 600;align-items: center;">
                  <div style="font-size:1.4em">
                    {{deviceInfo.pm25}}
                  </div>
                  <div style="margin-left:10px;">μg/m³</div>
                </div>
              </div>
            </div>
            <div class="bottom">
              <div class="box1" >
                <div class="sjx"></div>
              </div>
              <div class="text"></div>
            </div>
          </div>
          <div class="commonGray">
            <div class="center">
              <div class="leftimgage">
                <img src="~@/assets/device/tvoc.png" style="width: 100%" />
              </div>
              <div class="righttext">
                <div>tVOC</div>
                <div style="display: flex;font-weight: 600;align-items: center;">
                  <div style="font-size:1.4em">    {{deviceInfo.tvoc}}</div>
                  <div style="margin-left:10px;">ppm</div>
                </div>
              </div>
            </div>
            <div class="bottom">
              <div class="box1" >
                <div class="sjx" style="left:5%"></div>
              </div>
              <div class="text"></div>
            </div>
          </div>
          <div class="commonGray">
            <div class="center">
              <div class="leftimgage">
                <img src="~@/assets/device/wendu.png" style="width: 80%" />
              </div>
              <div class="righttext">
                <div>温度</div>
                <div style="display: flex;font-weight: 600;align-items: center;">
                  <div style="font-size:1.4em">
                    {{deviceInfo.temperature}}
                  </div>
                  <div style="margin-left:10px;">℃</div>
                </div>
              </div>
            </div>
            <div class="bottom">
              <div class="box1" >
                <div class="sjx" style="left:20%"></div>
              </div>
              <div class="text"></div>
            </div>
          </div><div class="commonGray">
            <div class="center">
              <div class="leftimgage">
                <img src="~@/assets/device/shidu.png" style="width: 100%" />
              </div>
              <div class="righttext">
                <div>相对湿度</div>
                <div style="display: flex;font-weight: 600;align-items: center;">
                  <div style="font-size:1.4em">
                    {{deviceInfo.humidity}}
                  </div>
                  <div style="margin-left: 10px">%RH</div>
                </div>
              </div>
            </div>
            <div class="bottom">
              <div class="box1" >
                <div class="sjx" style="left:30%"></div>
              </div>
              <div class="text"></div>
            </div>
          </div><div class="commonGray">
            <div class="center">
              <div class="leftimgage">
                <img src="~@/assets/device/co2.png" style="width: 100%" />
              </div>
              <div class="righttext">
                <div>二氧化碳浓度</div>
                <div style="display: flex;font-weight: 600;align-items: center;">
                  <div style="font-size: 1.4em">
                        {{deviceInfo.co2}}
                      </div>
                  <div style="margin-left:10px;">ppm</div>
                </div>
              </div>
            </div>
            <div class="bottom">
              <div class="box1" >
                <div class="sjx" style="left:25%"></div>
              </div>
              <div class="text"></div>
            </div>
          </div><div class="commonGray">
            <div class="center">
              <div class="leftimgage">
                <img src="~@/assets/device/jiaquan.png" style="width: 100%" />
              </div>
              <div class="righttext">
                <div>甲醛浓度</div>
                <div style="display: flex;font-weight: 600;align-items: center;">
                  <div style="font-size: 1.4em">{{deviceInfo.formaldehyde}}</div>
                      <div style="margin-left: 10px">ppm</div>
                </div>
              </div>
            </div>
            <div class="bottom">
              <div class="box1" >
                <div class="sjx" style="left:25%"></div>
              </div>
              <div class="text"></div>
            </div>
          </div>
        </div>
      </div>
      <div class="rightbtm">
        <video
              ref="videoPlayer"
              id="videoPlayer"
              class="video"
              width="98%;"
              autoplay
              loop
              muted
              src="./video.mp4"
          ></video>
        <!-- <div class="topRight">
          <div class="topbox" style="top: 3%">
            <img
              src="~@/assets/home/icon1.png"
              style="height: 100%; width: auto"
            />
            <div
              style="
                color: #fff;
                font-size: 1.6em;
                margin-left: 1.5%;
                letter-spacing: 2px;
              "
            >
              紫外消杀统计
            </div>
            <img
              src="~@/assets/home/imgxx.png"
              style="margin-top: 2%; margin-left: 2%"
            />
            <div
              style="
                color: #fff;
                font-size: 1.6em;
                position: absolute;
                right: 5%;
                letter-spacing: 3px;
              "
            >
              消杀率99.9%
            </div>
          </div>
          <div class="staticChart">
            <barchart ref="barchart"></barchart>
          </div>
        </div>
        <div class="btmRight">
          <div class="topbox" style="top: 3%">
            <img
              src="~@/assets/home/icon1.png"
              style="height: 100%; width: auto"
            />
            <div
              style="
                color: #fff;
                font-size: 1.6em;
                margin-left: 1.5%;
                letter-spacing: 2px;
              "
            >
              设备监控视频
            </div>
            <img
              src="~@/assets/home/imgxx.png"
              style="margin-top: 2%; margin-left: 2%"
            />
          </div>
          <div class="videolist" id="videocontainer00">
            <div id="video5">
              <div id="video-container0"></div>
            </div>
          </div>
        </div> -->
      </div>
    </div>
  </section>
</template>

<script>
import "./home/home/ezuikit.js";
import barchart from "./home/home/echarts/barchart.vue";
import { getDeviceDtl } from "@/api/login";
import TtsRecorder from "../views/error/js/audio.js";
const ttsRecorder = new TtsRecorder();
import qs from 'qs'
export default {
  name: "",
  components: {
    barchart,
  },
  data() {
    return {
      videotoken: "",
      devicestatus: [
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
      cbwifi: [{}],
      timer1: null,
      timer2: null,
      devicesInfo: {
        co2: {},
        tvoc: {
          value: 0,
        },
        temperature: {
          value: 0,
        },
        humidity: {
          value: 0,
        },
        pm25: {},
      },
      token:'',
      timer3:null,
      timer4:null,
      weathy: {},
      deviceInfo:{
        co2:0,
        humidity:0,
        pm25:0,
        temperature:0,
        tvoc:0,
        formaldehyde:0
      }
    };
    
  },
  mounted() {
    this.getwebSocket()
    window.addEventListener("resize", this.resizeHandle);
    // this.getvideotoken();
    this.getData();
    this.timer1 = setInterval(() => {
      this.getData();
    }, 1000);
    this.getleftfk();
    this.timer2 = setInterval(() => {
      this.getleftfk();
    }, 1000);
    this.gethj()
    setTimeout(()=>{
      if(this.$route.path=='/deviceInfo'&&this.$route.query.auto=='1'){
         this.$router.push('/index?path=home')
       
      }
    },10000)
    this.gettq()
    this.getwebSocket1()
    // this.getRandom()
    // this.timer4 = setInterval(() => {
    //   this.getRandom();
    // }, 4000);
  },
  beforeDestroy() {
    clearInterval(this.timer2);
    clearInterval(this.timer3);
    // clearInterval(this.timer4);
    clearInterval(this.timer1);
    this.timer1 = null;
    this.timer2 = null;
    this.timer3 = null;
    // this.timer4 = null;
    if (window.player6) {
      window.player6.stop();
      window.player6 = null;
    }
  },
  destroyed() {
    /* 窗口变化时自适应 步骤三 组件被注销时，缩放函数是匿名函数，且仍然在事件监听列表中，
    因此匿名函数和匿名函数中用到的外部变量在组件注销后均不会被清理。
     所以要手动清理 */
    window.removeEventListener("resize", this.resizeHandle);
  },
  methods: {
    history() {
      this.$router.push("/home1");
    },
    getwebSocket1(){
      var _this = this;
      var ws = new WebSocket("ws://124.222.15.162:8080/ws/environment");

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
            _this.deviceInfo = msg
          }
         
      };
      // 连接关闭的回调函数
      ws.onclose = function() {};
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
            console.log(msg)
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
    jumphome(){
      this.$router.push('/bigscreen')
      // this.$router.push('/index')
    },
    gettq() {
      this.$http({
        url: "https://devapi.qweather.com/v7/weather/now?location=101210701&key=ab7608e22cba497fadc4eed0e72af81a",
      }).then(
        (res) => {
          this.weathy = res.data.now;
          console.log(this.weathy,'1232131')
        },
        (err) => {
          // console.log("err", err);
        }
      );
    },
    getRandom(){
      this.devicesInfo = {
        pm25: {
          value: (Math.random() * (22 - 20 + 1) + 22).toFixed(1),
        },
        tvoc: {
          value: (Math.random() * (0.30 - 0.25 + 1) + 0.3).toFixed(1)
        },
        temperature: {
          value: (Math.random() * (22 - 20 + 1) + 22)
        },
        humidity: {
          value: (Math.random() * (55 - 50 + 1) + 55)
        },
        co2: {
          value: (Math.random() * (700 - 650 + 1) + 700).toFixed(0)
        },
      }
    },
    gethj() {
      this.$http
        .post(
          "https://oauth.cleargrass.com/oauth2/token",
          qs.stringify({ grant_type: "client_credentials", scope: "device_full_access" }),
          {
            headers: {
              "content-type": "application/x-www-form-urlencoded",
              Authorization:
                "Basic S0ZKWTlxSFNnOjVhODJiNzJkOTMyODExZWU4MTlmYzIyYTYzZDFjZmNh",
            },
          }
        )
        .then((res) => {
          this.token = res.data.access_token;
          this.getsj();
          this.timer3 = setInterval(() => {
            this.getsj();
          }, 10000);
        });
    },
    getsj() {
      this.$http
        .get("https://apis.cleargrass.com/v1/apis/devices", {
          headers: {
            "content-type": "application/json",
            Authorization: `Bearer ${this.token}`,
          },
        })
        .then((res) => {
          this.devicesInfo = res.data.devices[0].data;
          // this.act();
        });
    },
    backhome() {
      this.$router.push("/index");
    },
    resizeHandle() {
      // this.$refs.barchart.resize();
    },
    getleftfk() {
      // 获取左侧
      getDeviceDtl("6c7fb2958b1f28c16ccyyz").then((res) => {
        this.cbwifi = res;
      });
    },
    async getData() {
      getDeviceDtl("6c5a24bc71d45b0595ybkz").then((res) => {
        this.devicestatus = res;
      });
    },
    getvideotoken() {
      this.$http
        .post(
          "https://open.ys7.com/api/lapp/token/get?appKey=23279140033f4924a12dd114fe4ce31c&appSecret=4bba4145468cba005fa52425f7b446d7",
          {
            appKey: "23279140033f4924a12dd114fe4ce31c",
            appSecret: "4bba4145468cba005fa52425f7b446d7",
          },
          {
            headers: {
              "content-type": "application/x-www-form-urlencoded",
            },
          }
        )
        .then((res) => {
          this.videotoken = res.data.data.accessToken;
          setTimeout(() => {
            this.videoplay();
          }, 500);
        });
    },
    videoplay() {
      var div = document.getElementById("videocontainer00");
      var w = div.offsetWidth - 30; // 返回元素的总宽度
      var h = 800; // 返回元素的总高度
      let jumpTitle;

      jumpTitle = "L22991174";

      var player6 = new EZUIKit.EZUIKitPlayer({
        id: "video-container0", // 视频容器ID
        accessToken: this.videotoken,
        url: `ezopen://open.ys7.com/${jumpTitle}/1.hd.live`,
        template: "9bde5a98ad2d43308028d7e9bede4dca",
        //plugin: ['talk'], // 加载插件，talk-对讲
        width: w,
        height: h,
      });
      window.player6 = player6;
    },
  },
};
</script>
<style>
.header-controls {
  display: none !important;
}
</style>
<style lang="scss" scoped>
.main-container2 {
  width: 100%;
  height: 100%;
  background: url("~@/assets/device/bg.png") no-repeat;
  background-size: 100% 100%;
}
.commonGray {
  width: 44%;
  height: 29%;
  background: url("~@/assets/device/commongray.png") no-repeat;
  background-size: 100% 100%;
  margin-left: 4%;
  .center {
    height: 60%;
    width: 100%;
    margin-top: 2%;
    display: flex;
    display: flex;
    align-items: center;
    .leftimgage {
      margin-left: 10%;
      width: 15%;
      height: 100%;
      display: flex;
      align-items: center;
    }
  }
  .righttext {
    color: #fff;
    font-size: 1.7em;
    margin-left: 10%;
  }
  .box1 {
    width: 93%;
    height: 40%;
    border-radius: 20px;
    background: linear-gradient(
      90deg,
      #7aff68 14.000000000000002%,
      #ffa61b 55.00000000000001%,
      #ff0000 100%
    );
    position: relative;
  }
  .sjx {
    width: 0;
    height: 0;
    border-top: 10px solid transparent;
    border-right: 10px solid transparent;
    border-left: 10px solid transparent;
    border-bottom: 10px solid #fff;
    position: absolute;
    bottom:-5px;
    left:20%;
  }
  .bottom {
    height: 25%;
    width: 92%;
    display: flex;
    align-items: center;
    color: #fff;
    position: relative;
    .text {
      margin-left: 3%;
      font-size: 1.2em;
    }
  }
}
.commonBox {
  width: 24%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}
.commonText {
  font-size: 28px;
  margin-left: 6%;
  color: #fff;
}
.staticChart {
  width: 100%;
  height: 76%;
}
.topbox {
  width: 100%;
  height: 20%;
  display: flex;
  align-items: center;
  padding-left: 3%;
  margin-top: 0.5%;
  position: relative;
}
.videolist {
  height: 72%;
  width: 100%;
  overflow: hidden;
  padding-left: 15px;
}
.centerinfo {
  width: 92%;
  background: rgba(103, 112, 139, 0.4);
  height: 18%;
  margin-left: 4%;
  margin-top: 1%;
  border-radius: 8px;
  display: flex;
  align-items: center;
}
.bottom {
  width: 92%;
  height: 61%;
  margin-left: 4%;
  margin-top: 1.5%;
  display: flex;
  .leftbtm {
    width: 49%;
    height: 100%;
    background: url("~@/assets/device/leftbg.png") no-repeat;
    background-size: 100% 100%;
  }
  .rightbtm {
    width: 49%;
    height: 100%;
    margin-left: 2%;
    background: url("~@/assets/device/leftbg.png") no-repeat;
    background-size: 100% 100%;
    display:flex;
    justify-content: center;
    align-items: center;
    .topRight {
      width: 100%;
      height: 45.5%;
      background: url("~@/assets/device/rightbg.png") no-repeat;
      background-size: 100% 100%;
      position: relative;
    }
    .btmRight {
      width: 100%;
      height: 46%;
      margin-top: 5%;
      background: url("~@/assets/device/rightbg.png") no-repeat;
      background-size: 100% 100%;
    }
  }
}
.header-title1 {
  letter-spacing: 3px;
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 45px;
  height: 82%;
  color: transparent;
  background: linear-gradient(to bottom, #fbfcfe 0%, #cfd9f7 50%, #a0b3ee 100%);
  -webkit-background-clip: text;
  background-clip: text;
  font-weight: 500;
}
.header {
  height: 10%;
  width: 100%;
  top: 0;
  background-size: 100% 100%;
  position: relative;
  &-title {
    color: #75deef;
    font-size: 30px;
    letter-spacing: 10px;
  }
  .leftrange {
    height: 100%;
    position: absolute;
    left: 1%;
    color: #75deef;
    font-size: 28px;
    display: flex;
    justify-content: center;
    align-items: center;
    width: 17%;
  }
  .selectRange {
    height: 100%;
    position: absolute;
    right: 0;
    top: 18%;
    .ivu-menu-horizontal {
      background: rgba(255, 255, 255, 0);

      &::after {
        height: 0;
      }

      .ivu-menu-item-active {
        border-bottom: 2px solid #264e5e;
      }

      .ivu-menu-item,
      .ivu-menu-submenu {
        color: #75deef;

        &:hover {
          border-bottom: 2px solid #264e5e;
        }
      }

      .ivu-select-dropdown {
        background: #09102e;

        .ivu-menu-item {
          color: #75deef;

          &:hover {
            border-bottom: 2px solid #264e5e;
            background-color: rgba(255, 255, 255, 0);
          }
        }
      }

      .ivu-menu-submenu-title {
        i {
          margin-right: 0;
        }

        .ivu-icon-ios-arrow-down {
          display: none;
        }
      }
    }
  }
}
@media screen and (min-width: 2500px) {
  .main-container2 {
    zoom: 1.5;
  }
}
</style>

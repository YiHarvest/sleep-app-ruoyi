<template>
 <v-scale-screen :fullScreen="true">
  <section class="container11">

    <div class="head" @click="jumpTherapy">
      <div class="title11">AI智能监测助眠系统</div>
    </div>
    <div class="divbtm">
      <div class="leftcontainer">
        <div class="bottom1">
          <div style="width: 100%; height: 50%; display: flex">
            <div style="width: 100%; height: 100%;display: flex;justify-content: center;align-items: center;padding:0 20px">
              <div style="width:20%;margin-right:40px;position: relative;">
                <img src="~@/assets/device/leftxl.png"  style="width:auto;height:280px"/>
                 <div style="display: flex;color:#fff;font-size:24px;position: absolute;top:80px;left:50px;align-items: baseline;justify-content: center;">
                   <div style="font-size:70px;">{{ newData.xl }}</div>
                   <div style="margin-left:10px; white-space: nowrap;">次/分</div>
                 </div>
              </div>
              <div style="width:46%;position: relative;">
                <img src="~@/assets/device/centerbg1.png" v-if="newData.rc" style="width:480px;height:auto;margin-top:10%;" class="rotate-img"/>
                <img src="~@/assets/device/centerbg1.png" v-else style="width:480px;height:auto;margin-top:10%;" />
                <img src="~@/assets/device/jiantou.png" style="width:510px;height:auto;margin-top:10%;position: absolute;top:200px;left:-15px;"/>
                 <div v-if="newData.rc" style="color:#D4DEE9;font-size:75px;position: absolute;left:163px;top:228px;font-weight:700;">
                   在床
                 </div>
                 <div  v-else style="color:#D4DEE9;font-size:75px;position: absolute;left:163px;top:228px;font-weight:700;">
                   离床

                 </div>
              </div>
              <div style="width:20%;position: relative;">
                <img src="~@/assets/device/righthx.png"  style="width:auto;height:280px"/>
                 <div style="display: flex;color:#fff;font-size:24px;position: absolute;top:80px;left:97px;align-items: baseline;justify-content: center;">
                   <div style="font-size:70px;">{{ newData.hx }}</div>
                   <div style="margin-left:10px; white-space: nowrap;">次/分</div>
                 </div>
              </div>
              <!-- <ecg ref="ecg" :chatData="chatData"></ecg> -->
            </div>
          </div>
          <div style="width: 100%; height: 58%">
            <!-- <div style="width:100%;height:70%;">
              <ysData :chatData="chatData" ref="ysData"></ysData>
            </div> -->
            <div style="width: 100%; height: 50%; padding-top: 10px">
              <div style="width: 100%; height: 75%">
                <div
                  style="
                    width: 100%;
                    margin-top: 20px;
                    height: 60%;
                    padding: 0 6%;
                    display: flex;
                  "
                >
                  <div
                    style="width: 1.6%; height: 100%"
                    v-for="(item, index) in statuSarr"
                    :key="index"
                    :style="{ background: filter(item) }"
                  ></div>
                </div>
              </div>
              <div
                style="
                  width: 100%;
                  height: 25%;
                  display: flex;
                  justify-content: center;
                  align-items: center;
                  margin-top:-3%;
                "
              >
                <div
                  style="
                    width: 3%;
                    height: 70%;
                    background: #218432;
                    margin-left: 1%;
                  "
                ></div>
                <div style="margin-left: 0.5%; color: #fff; font-size: 2.2em">
                  在床
                </div>
                <div
                  style="
                    width: 3%;
                    height: 70%;
                    background: #9e4839;
                    margin-left: 1%;
                  "
                ></div>
                <div style="margin-left: 0.5%; color: #fff; font-size: 2.2em">
                  离床
                </div>
                <div
                  style="
                    width: 3%;
                    height: 70%;
                    background: #7249b7;
                    margin-left: 1%;
                  "
                ></div>
                <div style="margin-left: 0.5%; color: #fff; font-size: 2.2em">
                  体动
                </div>
                <div
                  style="
                    width: 3%;
                    height: 70%;
                    background: #4fdadf;
                    margin-left: 1%;
                  "
                ></div>
                <div style="margin-left: 0.5%; color: #fff; font-size: 2.2em">
                  打鼾
                </div>
                <div
                  style="
                    width: 3%;
                    height: 70%;
                    background: #ea5f7e;
                    margin-left: 1%;
                  "
                ></div>
                <div style="margin-left: 0.5%; color: #fff; font-size: 2.2em">
                  坐起
                </div>
                <div
                  style="
                    width: 3%;
                    height: 70%;
                    background: #999dd4;
                    margin-left: 1%;
                  "
                ></div>
                <div style="margin-left: 0.5%; color: #fff; font-size: 2.2em">
                  睡眠
                </div>
              </div>
            </div>
            <div style="width: 100%; height: 30%; padding-top: 10px;margin-top:2%;">
              <!-- <div class="commontitle">
                <div
                  style="
                    color: #fff;
                    font-size: 28px;
                    font-weight: 600;
                    margin-top: 1%;
                  "
                  v-if="!showTq"
                >
                  睡眠环境
                </div>
                <div
                  style="
                    color: #fff;
                    font-size: 40px;
                    font-weight: 600;
                    margin-top: 1%;
                  "
                  v-if="showTq"
                >
                  睡眠环境
                </div>
              </div> -->
              <div
                style="
                  width: 100%;
                  height: 100%;
                  display: flex;
                  padding: 0 20px;
                "
              >
                <div class="smallbox0">
                  <div class="headbox">
                    <img src="~@/assets/device/PM2.5.png" style="width: 20%" />
                    <div style="font-size: 1.8em; color: #fff; margin-left: 3%">
                      PM2.5
                    </div>
                  </div>
                  <div class="bottombox">
                    <div style="font-size: 3em" class="boxText1">
                      {{deviceInfo.pm25}}
                    </div>
                    <div
                      class="boxText2"
                      style="
                        font-size: 1.8em;
                        margin-left: 3%;
                        margin-top: 2%;
                        font-family: 'yahei' !important;
                      "
                    >
                      μg/m³
                    </div>
                  </div>
                </div>
                <div
                  class="smallbox0 ml1"
                  v-for="(item, index) in deviceData"
                  :key="index"
                >
                  <div class="headbox">
                    <img
                      src="~@/assets/device/tvoc.png"
                      v-if="item.type == 1"
                      style="width: 20%"
                    />
                    <img
                      src="~@/assets/device/wendu.png"
                      v-if="item.type == 2"
                      style="width: 15%"
                    />
                    <img
                      src="~@/assets/device/shidu.png"
                      v-if="item.type == 3"
                      style="width: 17%"
                    />
                    <img
                      src="~@/assets/device/co2.png"
                      v-if="item.type == 4"
                      style="width: 20%"
                    />
                    <img
                      src="~@/assets/device/ty.png"
                      v-if="item.type == 5"
                      style="width: 20%"
                    />
                    <img
                      src="~@/assets/device/sy.png"
                      v-if="item.type == 6"
                      style="width: 20%"
                    />
                    <div
                      style="font-size: 1.7em; color: #fff; margin-left: 4%"
                      v-if="item.type == 4"
                    >
                      {{ item.name }}
                    </div>
                    <div
                      style="font-size: 1.7em; color: #fff; margin-left: 7%"
                      v-if="item.type != 4"
                    >
                      {{ item.name }}
                    </div>
                  </div>
                  <div class="bottombox">
                    <div style="font-size: 3em" class="boxText1">
                      {{ item.value }}
                    </div>
                    <div
                      class="boxText2"
                      style="
                        font-size: 1.8em;
                        margin-left: 3%;
                        margin-top: 2%;
                        font-family: 'yahei' !important;
                      "
                    >
                      {{ item.dw }}
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      <div class="centercontainer"></div>
      <div class="rightcontainer">
        <div class="commontitle2">
          <img
            src="../assets/bedroom/commonicon.png"
            style="width: 6%; height: auto"
          />
          <img
            src="../assets/bedroom/ai.png"
            style="width: 17.6%; height: auto; margin-left: 2%"
          />
          <el-button
            type="primary"
            style="margin-left: 20px"
            @click="changeButton"
            >{{ qhbutton }}</el-button
          >
        </div>
        <div class="contact">
          <div class="contactbox">
            <div class="searchbox">
              <textarea
                class="inputs"
                v-model="inputMsg"
                @keyup.enter="sendText"
                ref="inputNameCardN"
                placeholder="请输入内容或直接唤醒管家语音对话"
              />
              <el-button
                @click="sendText"
                class="btn1"
                style="
                  position: absolute;
                  right: 6%;
                  top: 100%;
                  width: 100px;
                  height: 41px;
                  background: rgba(255, 255, 255, 0.5);
                  color: #fff;
                  border: none;
                  font-size: 20px;
                  line-height: 15px;
                "
                >发送</el-button
              >
            </div>
            <div class="overflowbox" ref="chatContent">
              <div class="chat-wrapper" v-for="item in chatList" :key="item.id">
                <div class="chat-friend" v-if="item.uid !== '1001'">
                  <div
                    class="chat-text"
                    v-if="item.chatType == 0"
                    style="padding-bottom: 33px"
                  >
                    {{ item.msg }}
                    <img
                      src="../assets/bedroom/copy.png"
                      style="
                        width: 28px;
                        height: auto;
                        cursor: pointer;
                        position: absolute;
                        right: 5%;
                        bottom: 5%;
                      "
                      @click="copy(item)"
                    />
                  </div>
                  <div class="chat-img" v-if="item.chatType == 1">
                    <img
                      :src="item.msg"
                      alt="表情"
                      v-if="item.extend.imgType == 1"
                      style="width: 100px; height: 100px"
                    />
                    <el-image
                      :src="item.msg"
                      :preview-src-list="srcImgList"
                      v-else
                    >
                    </el-image>
                  </div>
                  <div class="chat-img" v-if="item.chatType == 2">
                    <div class="word-file">
                      <FileCard
                        :fileType="item.extend.fileType"
                        :file="item.msg"
                      ></FileCard>
                    </div>
                  </div>
                  <div class="info-time">
                    <img :src="item.headImg" alt="" />
                    <span>{{ item.name }}</span>
                    <span>{{ item.time }}</span>
                    <!-- <el-button type="primary" size="mini" style="margin-left:30px" @click="copy(item)">复制</el-button> -->
                  </div>
                </div>
                <div class="chat-me" v-else>
                  <div class="chat-text" v-if="item.chatType == 0">
                    {{ item.msg }}
                  </div>
                  <div class="chat-img" v-if="item.chatType == 1">
                    <img
                      :src="item.msg"
                      alt="表情"
                      v-if="item.extend.imgType == 1"
                      style="width: 100px; height: 100px"
                    />
                    <el-image
                      style="max-width: 300px; border-radius: 10px"
                      :src="item.msg"
                      :preview-src-list="srcImgList"
                      v-else
                    >
                    </el-image>
                  </div>
                  <div class="chat-img" v-if="item.chatType == 2">
                    <div class="word-file">
                      <FileCard
                        :fileType="item.extend.fileType"
                        :file="item.msg"
                      ></FileCard>
                    </div>
                  </div>
                  <div class="info-time">
                    <span>{{ item.name }}</span>
                    <span>{{ item.time }}</span>
                    <img :src="item.headImg" alt="" />
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
  <audio muted controls autoplay ref="audio" class="aud" v-show="false">
      <source :src="mp3url" />
    </audio>
</v-scale-screen>
</template>

<script>
import { getDeviceDtl,getDtitDeviceInfo } from "@/api/login";
import ecg from "./ecg.vue";
import bar from "./barchart.vue";
import Speech from "speak-tts";
import hisData from "./hisData.vue";
import ysData from "./ysData.vue";
import qs from "qs";
import TtsRecorder from "./error/js/audio.js";

const ttsRecorder = new TtsRecorder();
export default {
  name: "",
  data() {
    return {
      // postUrl: "http://124.222.15.162:8889/chat",
      postUrl: "http://124.222.15.162:8080/xfxh/chat",
      postUrl1: "http://172.16.22.36:8080/chatWithStream",
      percentage: 0,
      es: null,
      aaa: false,
      mp3url: "",
      typingTexts: [],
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
      refreshKey: 0,
      qhbutton: "切换GPT模型",
      text: "",
      chatList: [],
      speech: null,
      deviceInfo:{
        co2:0,
        humidity:0,
        pm25:0,
        temperature:0,
        tvoc:0,
        formaldehyde:0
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
      deviceData: [
        // {
        //   name: "TVOC",
        //   dw: "ppm",
        //   value: 0,
        //   type: 1,
        // },
        {
          name: "室温",
          dw: "℃",
          value: 0,
          type: 2,
        },
        // {
        //   name: "相对湿度",
        //   dw: "%RH",
        //   value: 0,
        //   type: 3,
        // },
        {
          name: "二氧化碳",
          dw: "ppm",
          value: 0,
          type: 4,
        },
        {
          name: "室内光照",
          dw: "lux",
          value: 0,
          type: 5,
        },
        {
          name: "室内噪音",
          dw: "dB",
          value: 0,
          type: 6,
        },
      ],
      devicecd: 0,
      ccc: 0,
      timer1: null,
      timer2: null,
      showgif: true,
      titlecenter: "",
      testnum: 0,
      loading: false,
      chatData: [],
      inputMsg: "",
      flag: true,
      timer3: null,
      divHeight: 0,
      showwarming: true,
      synth: null,
      userId: "",
      chatId: "",
      timer4: null,

      volice: null,
      historyData: {
        hx: 10,
        tw: 10,
        xl: 10,
        xy: 10,
        xya: "120/84",
      },
      xueya1: "0",
      showTq: false,
      xueya2: "0",

      flagMusic: false,
      statuSarr: [],
      spo2: "0",
      heart2: "",
      newData:{
        xl:0,
        hx:0,
        rc:false,
      }
    };
  },
  components: {
    ecg,
    bar,
    hisData,
    ysData,
  },
  watch: {},
  mounted() {
    this.userId = 10000;
    this.chatId = this.userId.toString() + new Date().getTime().toString();
    var _this = this
    this.getwebSocketChart();
    this.resizeHandle1();
    this.getwebSocketVolice();
    this.getdevice()
    this.connect()
    this.getWebsocketsleep()
    //this.getHisechart()
    setInterval(()=>{
      _this.connect()
      _this.getdevice()
    },30000)
    window.addEventListener("resize", this.resizeHandle1);
  },
  beforeDestroy() {
    clearInterval(this.timer1);
    this.timer1 = null;
    clearInterval(this.timer2);
    this.timer2 = null;
    clearInterval(this.timer4);
    this.timer4 = null;
    window.removeEventListener("resize", this.resizeHandle1);
    this.cancelMsg()
    this.disconnect()
  },
  methods: {
    filter(item) {
      if (item.status == 1) {
        return "#9E4839";
      } else if (item.status == 2) {
        return "#7249B7";
      } else if (item.status == 3) {
        return "#EA5F7E";
      } else if (item.status == 4) {
        return "#999DD4";
      } else if (item.status == 5) {
        return "#218432";
      } else if (item.status == 6) {
        return "#218432";
      } else if (item.status == 7) {
        return "#4FDADF";
      } else if (item.status == 8) {
        return "#218432";
      }
    },
    showHis() {
      this.$refs.hisData.showHis1();
    },
    getWebsocketsleep(){
      var _this = this;

      var ws = new WebSocket("ws://127.0.0.1:8080/ws/tcp");

      // 连接成功时触发
      ws.onopen = function (item) {
        // console.log(item)
        console.log("链接成功");
      };
      // 连接失败时触发
      ws.onerror = function () {
        console.log("链接失败");
      };
      // 发送数据
      // ws.send(); // 向服务端发送请求

      // 接收消息时触发
      ws.onmessage = function (MessagEvent) {
        if (MessagEvent && MessagEvent.data) {
          let msg = JSON.parse(MessagEvent.data);
          if (msg.statuSarr == 4) {
            console.log("睡着了");
          }
          if (_this.statuSarr.length < 60) {
            _this.statuSarr.push(msg);
          } else {
            _this.statuSarr.splice(0, 1);
            _this.statuSarr.push(msg);
          }
          // newData:{
          //   xl:0,
          //   hx:0,
          //   rc:false,
          // }
          _this.newData.hx = msg.breath;
          _this.newData.xl = msg.heart;
          //音乐的 忘记什么逻辑了 先不改
          if (!_this.flagMusic) {
            if (msg.flag == "1") {
              //  躺下去触发的
              _this.flagMusic = true;
              let music1 = new Audio(); //建立一个music1对象
              music1 = require("./sleep.mp3"); //通过require引入音频
              _this.$refs.audio.src = music1; //此处的audio为代码ref="audio"中的audio
              _this.$refs.audio.play(); //play()为播放函数
            } else if (msg.flag == "0") {
              //  站起来触发的
            }
          } else {
            if (msg.flag == "1") {
            } else if (msg.flag == "0") {
              _this.flagMusic = false;
              if (
                _this.$refs.audio &&
                _this.$refs.audio.src &&
                !_this.$refs.audio.paused
              ) {
                _this.$refs.audio.pause();
              }
            }
          }
          // 床垫取历史数据
          if (msg.flag == "1") {
            _this.hmbFlag = true;
            //  躺下去触发的
            _this.newData.rc = true;
          } else if (msg.flag == "0") {
            //  站起来触发的
            _this.newData.rc = false;
          }
        }
      };
      // 连接关闭的回调函数
      ws.onclose = function () {};
    },
    getdevice(){
      getDtitDeviceInfo("dtit-640-9").then((res) => {
         
          this.deviceInfo = res.data.data;
          // this.deviceData[0].value = this.deviceInfo.tvoc
          this.deviceData[0].value = (this.deviceInfo.temp/100).toFixed(1)
          // this.deviceData[0].value = (this.deviceInfo.humidity/100).toFixed(1)
          this.deviceData[1].value = this.deviceInfo.co2
          this.deviceData[2].value = this.deviceInfo.lux
          this.deviceData[3].value = this.deviceInfo.db
      });
    },
    connect(){
      this.$http
          .get("http://127.0.0.1:8080/ws/client/connect?deviceId=4d475938373931383039")
          .then((res) => {
            
          });
    },
    disconnect(){
      this.$http
          .get("http://127.0.0.1:8080/ws/client/disconnect?deviceId=4d475938373931383039")
          .then((res) => {
            
          });
    },
    jumpTherapy() {
      this.$router.push("/sleeptherapy");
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
            _this.deviceData[0].value = msg.tvoc
            _this.deviceData[1].value = msg.temperature
            _this.deviceData[2].value = msg.humidity
            _this.deviceData[3].value = msg.co2
            _this.deviceData[4].value = (
              Math.random() * (400 - 380 + 1) +
              380
            ).toFixed(0);
            _this.deviceData[5].value = (
              Math.random() * (40 - 20 + 1) +
              20
            ).toFixed(0);
          }
         
      };
      // 连接关闭的回调函数
      ws.onclose = function() {};
    },
    sendText() {
      this.cancelMsg();

      if (!this.flag) {
        return this.$message({
          message: "一次只能回答一个问题哦~",
          type: "warning",
        });
      }
      if (!this.inputMsg) {
        return this.$message({
          message: "消息不能为空哦~",
          type: "warning",
        });
      }
      this.flag = false;
      if (this.inputMsg) {
        let chatMsg = {
          headImg: require("../assets/bedroom/xiaobai.jpg"),
          name: "User",
          time: this.getTime(),
          msg: this.inputMsg,
          chatType: 0, //信息类型，0文字，1图片
          uid: "1001", //uid
        };
        this.sendMsg(chatMsg);
        // this.getEventSourcePolyfill(this.inputMsg); 这个长链接，先改成调用chat
        this.getChatMsg(this.inputMsg);
        this.inputMsg = "";
      } else {
        this.$message({
          message: "消息不能为空哦~",
          type: "warning",
        });
      }
    },
    changeButton() {
      if (this.qhbutton == "切换星火模型") {
        this.qhbutton = "切换GPT模型";
        this.$http
          .get("http://127.0.0.1:8080/mqtt/xfxh?flag=0")
          .then((res) => {
            this.$message.success("模型切换成功");
          });
      } else {
        this.qhbutton = "切换星火模型";
        this.$http
          .get("http://127.0.0.1:8080/mqtt/xfxh?flag=1")
          .then((res) => {
            this.$message.success("模型切换成功");
          });
      }
    },
    resizeHandle1() {
      if (window.innerWidth > 2300) {
        this.showTq = true;
      } else {
        this.showTq = false;
      }
      // this.$refs.hisData.resize();
      // this.$refs.ecg.resize();
      // this.$refs.ysData.resize();
      // this.$refs.bar.resize();
    },
    gethj() {
      this.$http
        .post(
          "https://oauth.cleargrass.com/oauth2/token",
          qs.stringify({
            grant_type: "client_credentials",
            scope: "device_full_access",
          }),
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
          this.timer2 = setInterval(() => {
            this.getsj();
          }, 5000);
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
          // this.deviceData[0].value = this.devicesInfo.tvoc.value / 100;
          // this.deviceData[1].value =
          //   this.devicesInfo.temperature.value.toFixed(1);
          // this.deviceData[2].value = this.devicesInfo.humidity.value.toFixed(1);
          // this.deviceData[3].value = this.devicesInfo.co2.value.toFixed(0);
          // this.deviceData[4].value = (
          //   Math.random() * (400 - 380 + 1) +
          //   380
          // ).toFixed(0);
          // this.deviceData[5].value = (
          //   Math.random() * (40 - 20 + 1) +
          //   20
          // ).toFixed(0);
          // this.act();
        });
    },
    //语音播报
    speak(text) {
      this.speech.speak({ text: "text" }).then(() => {
        // console.log("播报完成...");
      });
    },
    closeWarming() {
      this.showwarming = false;
    },
    getwebSocketVolice() {
      var _this = this;
      var ws = new WebSocket("ws://127.0.0.1:8080/ws/yuyin");
      // var ws = new WebSocket("ws://192.168.219.168:8080/ws/yuyin");
      // 连接成功时触发
      ws.onopen = function (item) {
        // console.log(item)
        console.log("链接成功");
      };
      // 连接失败时触发
      ws.onerror = function () {
        console.log("链接失败");
      };
      // 发送数据
      // ws.send(); // 向服务端发送请求

      // 接收消息时触发
      ws.onmessage = function (MessagEvent) {
        if (MessagEvent && MessagEvent.data) {
          var msg = JSON.parse(MessagEvent.data);
          // console.log(msg);
          if (msg.role == "user") {
            if (msg.flag == "1") {
              //只用读不用显示
              _this.initSpeak(msg.content);
            } else {
              let chatMsg = {
                headImg: require("../assets/bedroom/xiaojin.jpg"),
                name: "User",
                time: _this.getTime(),
                msg: msg.content,
                chatType: 0, //信息类型，0文字，1图片
                uid: "1001", //uid
                id: _this.chatList.length,
              };
              _this.sendMsg(chatMsg);
              // 要显示不要读
            }
          } else if (msg.role == "assistant") {
            let chatMsg = {
              headImg: require("../assets/bedroom/xiaobai.jpg"),
              name: "管家",
              time: _this.getTime(),
              msg: msg.content,
              chatType: 0, //信息类型，0文字，1图片
              uid: "1002", //uid
            };
            _this.sendMsg(chatMsg);
            // 返回的要显示也要读
            _this.initSpeak(msg.content);
          } else {
            // _this.TableData[0].value = msg.breathe;
            // _this.TableData[1].value = msg.Heart;
            // _this.TableData[2].value = msg.Spo2;
            _this.xueya1 = msg.Dbp;
            _this.xueya2 = msg.Sys;
            _this.heart2 = msg.Heart;
            _this.spo2 = msg.Spo2;
          }
        }
        // if(msg.presenceTargetType){
        //   console.log(msg)
        // }
      };
      // 连接关闭的回调函数
      ws.onclose = function () {};
    },
    resetHis() {
      this.historyData.hx = 0;
      this.historyData.tw = 0;
    },
    getNolice() {
      var _this = this;
      var ws = new WebSocket("ws://192.168.14.78:8888/ws/zaoyin");

      // 连接成功时触发
      ws.onopen = function (item) {
        // console.log(item)
        console.log("链接成功11");
      };
      // 连接失败时触发
      ws.onerror = function () {
        console.log("链接失败");
      };
      // 发送数据
      // ws.send(); // 向服务端发送请求

      // 接收消息时触发
      ws.onmessage = function (MessagEvent) {
        if (MessagEvent && MessagEvent.data) {
          let msg = JSON.parse(MessagEvent.data);
          console.log(msg);
        }
      };
      // 连接关闭的回调函数
      ws.onclose = function () {};
    },
    getwebSocketChart() {
      var _this = this;
      // var ws = new WebSocket("ws://192.168.219.168:8080/ws/chart");
      var ws = new WebSocket("ws://127.0.0.1:8080/ws/chart");

      // 连接成功时触发
      ws.onopen = function (item) {
        // console.log(item)
        console.log("链接成功");
      };
      // 连接失败时触发
      ws.onerror = function () {
        console.log("链接失败");
      };
      // 发送数据
      // ws.send(); // 向服务端发送请求

      // 接收消息时触发
      ws.onmessage = function (MessagEvent) {
        if (MessagEvent && MessagEvent.data) {
          let msg = JSON.parse(MessagEvent.data);
          _this.chatData = msg;
          _this.$refs.ecg.init();
        }
      };
      // 连接关闭的回调函数
      ws.onclose = function () {};
    },

    copy(item) {
      var text = item.msg;
      var oInput = document.createElement("input");
      oInput.value = text;
      document.body.appendChild(oInput);
      oInput.select();
      document.execCommand("copy");
      oInput.remove();

      this.$message({
        message: "复制成功",
        type: "success",
      });
    },
    getTime() {
      const dateTime = new Date();

      const year = dateTime.getFullYear();
      const month =
        dateTime.getMonth() + 1 > 9
          ? dateTime.getMonth() + 1
          : "0" + (+dateTime.getMonth() + 1);
      const day =
        dateTime.getDate() > 9 ? dateTime.getDate() : "0" + dateTime.getDate();

      const hour =
        dateTime.getHours() > 9
          ? dateTime.getHours()
          : "0" + dateTime.getHours();
      const minute =
        dateTime.getMinutes() > 9
          ? dateTime.getMinutes()
          : "0" + dateTime.getMinutes();
      const second =
        dateTime.getSeconds() > 9
          ? dateTime.getSeconds()
          : "0" + dateTime.getSeconds();

      return `${year}-${month}-${day} ${hour}:${minute}:${second}`;
    },
    //发送信息
    sendMsg(msgList) {
      this.chatList.push(msgList);

      this.scrollBottom();
      // this.$refs.inputNameCardN.focus()
    },
    getEventSourcePolyfill(msg) {
      var _this = this;
      this.es = new EventSourcePolyfill(
        this.postUrl + `?message=${encodeURIComponent(msg)}`,
        {}
      );

      this.es.onopen = function (event) {
        // console.log("连接成功");
        _this.flag = true;
        _this.text = "";
        let chatMsg = {
          headImg: require("../assets/bedroom/xiaojin.jpg"),
          name: "管家",
          time: _this.getTime(),
          msg: _this.text,
          chatType: 0, //信息类型，0文字，1图片
          uid: "1002", //uid
          id: _this.chatList.length,
        };
        _this.sendMsg(chatMsg);
      };

      this.es.onmessage = function (event) {
        if (event.data == "DONE") {
          _this.es.close();
          _this.flag = true;
        } else {
          _this.text = _this.text + "" + event.data;
          _this.flag = false;
          _this.chatList[_this.chatList.length - 1].msg = _this.text;
          _this.scrollBottom();
        }
        // to to something…
      };

      this.es.onerror = function (error) {
        // 监听错误
        console.log("错误");
      };
    },
    getChatMsg(msg) {
      this.typingTexts = [""];
      this.aaa = false;
      if (this.qhbutton == "切换星火模型") {
        this.postUrl = "http://124.222.15.162:8080/chat";
      } else {
        this.postUrl = "http://124.222.15.162:8080/xfxh/chat";
      }
      this.$http
        .post(this.postUrl, {
          message: msg,
          userId: this.userId,
          chatId: this.chatId,
          chatType: 0,
        })
        .then((res) => {
          this.flag = true;
          this.aaa = true;
          this.text = res.data;
          clearInterval(this.timer3);
          this.timer3 = null;
          this.percentage = 100;
          this.typingTexts = [res.data];
          let chatMsg = {
            headImg: require("../assets/bedroom/xiaojin.jpg"),
            name: "管家",
            time: this.getTime(),
            msg: this.text,
            chatType: 0, //信息类型，0文字，1图片
            uid: "1002", //uid
            id: this.chatList.length,
          };
          this.sendMsg(chatMsg);
          this.initSpeak(res.data);
        });
    },
    animation(obj, target, fn1) {
      // console.log(fn1);
      // fn是一个回调函数，在定时器结束的时候添加
      // 每次开定时器之前先清除掉定时器
      clearInterval(obj.timer);
      obj.timer = setInterval(function () {
        // 步长计算公式  越来越小
        // 步长取整
        var step = (target - obj.scrollTop) / 10;
        step = step > 0 ? Math.ceil(step) : Math.floor(step);
        if (obj.scrollTop >= target) {
          clearInterval(obj.timer);
          // 如果fn1存在，调用fn
          if (fn1) {
            fn1();
          }
        } else {
          // 每30毫秒就将新的值给obj.left
          obj.scrollTop = obj.scrollTop + step;
        }
      }, 10);
    },
    //获取窗口高度并滚动至最底层
    scrollBottom() {
      let _this = this;
      this.$nextTick(() => {
        const scrollDom = this.$refs.chatContent;
        _this.animation(
          scrollDom,
          scrollDom.scrollHeight - scrollDom.offsetHeight
        );
      });
    },
    getHisechart() {
      for (let i = 0; i < 120; i++) {
        if (i < 10) {
          this.statuSarr.push({ status: 1 });
        } else if (i < 20) {
          this.statuSarr.push({ status: 1 });
        } else if (i < 25) {
          this.statuSarr.push({ status: 1 });
        } else if (i < 40) {
          this.statuSarr.push({ status: 1 });
        } else if (i < 45) {
          this.statuSarr.push({ status: 1 });
        } else if (i < 95) {
          this.statuSarr.push({ status: 1 });
        }
      }
    },
    emit(item) {
      this.statuSarr = item;
    },
    initSpeak(message) {
      this.cancelMsg();
      // this.synth = window.speechSynthesis; // 启用文本
      // const msg = new SpeechSynthesisUtterance();
      // msg.text = message;
      // msg.lang = "zh-CN"; // 使用的语言:中文
      // msg.volume = 2; // 声音音量：1
      // msg.rate = 1.4; // 语速：1
      // msg.pitch = 1; // 音高：1
      // // console.log(this.synth, msg);
      // this.synth.speak(msg); // 播放
      //要合成的文本
      //  if(message.code!=500){
      ttsRecorder.setParams({
        // 文本内容
        text: message,
        // 角色
        voiceName: "x4_lingxiaoshan_casualnews",
        // 语速
        speed: 55,
        // 音量
        voice: 50,
      });
      ttsRecorder.start();
      //  }
    },
    cancelMsg() {
      // if (this.synth) {
      //   const msg = new SpeechSynthesisUtterance();
      //   msg.text = "";
      //   msg.lang = "zh-CN";
      //   this.synth.cancel(msg); // 取消该次语音播放
      // }
      ttsRecorder.stop();
    },
    async getData() {
      let deviceid;
      if (this.$route.query.back == "1") {
        deviceid = "6c7fb2958b1f28c16ccyyz";
      } else {
        deviceid = "6c61fcf54cefbdbc5akbez";
      }
      getDeviceDtl(deviceid).then((res) => {
        this.cbwifi = res;
      });
    },
    backhome() {
      this.$router.push("/portal");
    },
  },
};
</script>
<style>
.el-progress-bar__innerText {
  color: #fff !important;
  font-size: 2em;
}

.el-progress-bar__outer {
  background: #3a7db9 !important;
  border: 1px solid #6ab1e3;
}

.el-progress-bar__inner {
  background: url("../assets/bedroom/jdtbg.png");
}
</style>
<style lang="scss" scoped>
* {
  font-family: "思源黑体" !important;
}
.inputs::placeholder {
  color: #fff !important;
}

.container11 {
  width: 100%;
  height: 100%;
  // background: url("../assets/bedroom/bedroomBgc.png") no-repeat;
  background: #010F28;
  background-size: 100% 100%;
  overflow: hidden;
  position: relative;
  font-size: 12px;
  .title1 {
    width: 100%;
    height: 11%;
    position: relative;
  }

  .divbtm {
    width: 100%;
    height: 86%;
    display: flex;
    flex-direction: inherit;
    margin-top: -1%;
    .bottom {
      width: 100%;
      height: 79%;
      padding: 1% 0% 1% 0%;

      .templbox {
        width: 100%;
        height: 50%;
        padding: 0% 8% 0% 3%;
        display: flex;
        align-items: center;
      }

      .bloodbox {
        width: 100%;
        height: 50%;
        display: flex;
        padding: 0% 8% 0% 3%;
        align-items: center;
      }
    }

    .leftcontainer {
      width: 56%;
      height: 98.5%;
      margin-left: 1%;
      background: rgba(36, 41, 75,.5);
      border:1px solid #14376B;
      border-radius: 4px;
      margin-top: 1%;
      .lefttop {
        width: 100%;
        height: 48%;
        background: url("../assets/bedroom/top.png") no-repeat;
        background-size: 100% 100%;
        padding: 1%;
      }

      .leftbottom {
        width: 100%;
        height: 29%;
        background: url("../assets/bedroom/bottom.png") no-repeat;
        background-size: 100% 100%;
        margin-top: 1%;
      }
    }

    // .centercontainer {
    //   width: 19%;
    //   height: 100%;
    //   position: relative;
    // }

    .rightcontainer {
      width: 41%;
      height: 98.5%;
      margin-left: 1%;
      // background: url("../assets/bedroom/rightbox.png") no-repeat;
      background: rgba(36, 41, 75,.5);
      border:1px solid #14376B;
      border-radius: 4px;
      background-size: 100% 100%;
      margin-top: 1%;

      // background: lightblue;
      .righttop {
        width: 100%;
        height: 46%;
        background: url("../assets/bedroom/righttop.png") no-repeat;
        background-size: 100% 100%;
        padding: 4.1% 3% 0% 5%;
      }

      .rightbottom {
        width: 100%;
        height: 54%;
        background: url("../assets/bedroom/rightbottom.png") no-repeat;
        background-size: 100% 100%;
        padding: 4.1% 3% 0% 5%;
      }
    }
  }

  .commontitle {
    width: 100%;
    height: 9%;
    display: flex;
    align-items: center;
    padding-left: 1%;
    position: relative;
    padding-top: 1%;
  }

  .commontitle1 {
    width: 100%;
    height: 16%;
    display: flex;
    align-items: center;
    padding-left: 5%;
    position: relative;
    top: -0.2%;
  }

  .commontitle2 {
    width: 100%;
    height: 12%;
    display: flex;
    align-items: center;
    padding-left: 5%;
    position: relative;
  }

  .centerbottom {
    width: 83%;
    height: 79%;
    padding: 1% 0% 1% 3%;

    .topinfo {
      width: 100%;
      height: 50%;
      display: flex;
      padding-top: 1%;
    }

    .bottominfo {
      width: 100%;
      height: 50%;
      display: flex;
      padding-top: 1%;
    }

    .smalldiv {
      width: 45%;
      height: 100%;
      background: url("../assets/bedroom/circlebg.png") no-repeat;
      background-size: 100% 100%;
    }

    .lcenterbox {
      width: 100%;
      height: 45%;
      display: flex;
      justify-content: center;
      align-items: center;
    }

    .btmbox {
      width: 100%;
      height: 55%;
      padding-left: 10%;
      display: flex;
      align-items: center;
    }
  }

  .video {
  }

  .containertext {
    font-size: 21px;
    color: #fff;
    padding: 0 20px;
    height: 81%;
    overflow-y: scroll;
    width: 123%;
    margin-left: -24%;
  }
}

.typing {
  height: 100%;
}

.videocontainer {
  position: absolute;
  top: 20%;
  width: 90%;
  height: 64%;
}
.smallbox0 {
  width: 16%;
  height: 100%;
  background: rgba(85, 149, 213, 0.3);
  border-radius: 4px;
  color: #fff;

  .headbox {
    width: 100%;
    height: 45%;
    padding-left: 5%;
    display: flex !important;
    align-items: center;
  }

  .bottombox {
    width: 100%;
    height: 60%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-top: -3%;
  }
}
.contact {
  width: 100%;
  height: 85%;
  padding: 0 5% 0 5%;
  margin-top: -3%;
}

.contactbox {
  width: 100%;
  height: 96%;
  position: relative;

  .searchbox {
    position: absolute;
    bottom: 2%;
    width: 100%;
    height: 50px;
    display: flex;
  }

  .overflowbox {
    width: 100%;
    height: 90%;
    overflow-y: scroll;
    padding-right: 3%;
  }
}

.boxinput {
  width: 50px;
  height: 50px;
  background-color: rgb(66, 70, 86);
  border-radius: 15px;
  border: 1px solid rgb(80, 85, 103);
  position: relative;
  cursor: pointer;
  margin-left: 20px;
  margin-top: 5%;
  img {
    width: 30px;
    height: 30px;
    position: absolute;
    left: 50%;
    top: 50%;
    transform: translate(-50%, -50%);
  }
}

.send {
  background-color: rgb(29, 144, 245);
  border: 0;
  transition: 0.3s;
  box-shadow: 0px 0px 5px 0px rgba(0, 136, 255);

  &:hover {
    box-shadow: 0px 0px 10px 0px rgba(0, 136, 255);
  }
}

.inputs {
  width: 97%;
  height: 100px;
  background-color: rgba(255, 255, 255, 0.2);
  border-radius: 10px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  padding: 10px 10% 10px 10px;
  box-sizing: border-box;
  transition: 0.2s;
  font-size: 20px;
  color: #fff;
  font-weight: 100;

  &:focus {
    outline: none;
  }
}
.chat-wrapper {
  position: relative;
  word-break: break-all;
  .chat-friend {
    width: 100%;
    float: left;
    margin-bottom: 20px;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    align-items: flex-start;
    position: relative;
    .chat-text {
      max-width: 80%;
      padding: 20px;
      border-radius: 20px 20px 20px 5px;
      background-color: #374675;
      position: relative;
      color: #fff;
      font-size: 25px;
      &:hover {
        background-color: #374675;
      }
    }
    .chat-img {
      img {
        width: 100px;
        height: 100px;
      }
    }
    .info-time {
      margin: 10px 0;
      color: #fff;
      font-size: 18px;
      img {
        width: 30px;
        height: 30px;
        border-radius: 50%;
        vertical-align: middle;
        margin-right: 10px;
      }
      span:last-child {
        color: #fff;
        margin-left: 10px;
        vertical-align: middle;
      }
    }
  }
  .chat-me {
    width: 100%;
    float: right;
    margin-bottom: 20px;
    position: relative;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    align-items: flex-end;
    .chat-text {
      float: right;
      max-width: 90%;
      padding: 20px;
      border-radius: 20px 20px 5px 20px;
      background-color: #374675;
      position: relative;
      color: #fff;
      font-size: 25px;
      right: 2%;
      &:hover {
        background-color: #374675;
      }
    }
    .chat-img {
      img {
        max-width: 300px;
        max-height: 200px;
        border-radius: 10px;
      }
    }
    .info-time {
      margin: 10px 0;
      color: #fff;
      font-size: 18px;
      display: flex;
      justify-content: flex-end;

      img {
        width: 30px;
        height: 30px;
        border-radius: 50%;
        vertical-align: middle;
        margin-left: 10px;
      }
      span {
        line-height: 30px;
      }
      span:first-child {
        color: #fff;
        margin-right: 10px;
        vertical-align: middle;
      }
    }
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
.warningbox {
  width: 17%;
  height: 80px;
  background: #fef0f0;
  border-radius: 10px;
  position: fixed;
  top: 14%;
  left: 41.4%;
  border: 1px solid #fde2e2;
  display: flex;
}
.bottom1 {
  width: 100%;
  height: 98.5%;
  // background: url("../assets/bedroom/top1.png") no-repeat;
  margin-top: 0%;
  background-size: 100% 100%;
  position: relative;
}
.head {
  width: 100%;
  height: 143px;
  background: url("~@/assets/home/head.png") no-repeat;
  background-size: cover;
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 50px;
  padding-bottom: 50px;
  font-weight: 700;
  .title11 {
    background-image: -webkit-linear-gradient(
      bottom,
      #f9fafe,
      #becbf4,
      #96acec
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }
}
</style>
<style>
@media (min-width: 2500px) {
  .headbox {
    font-size: 23px;
  }
  .boxText {
    font-size: 37px !important;
  }
  .boxText1 {
    font-size: 47px !important;
  }
  .boxText2 {
    font-size: 30px !important;
  }
  .boxinput {
    width: 100px !important;
    height: 100px !important;
    margin-top: 0% !important;
  }
  .boxinput img {
    width: 50px !important;
    height: 50px !important;
  }
  .progress {
    bottom: -0.5% !important;
  }
  .chat-text {
    font-size: 27px !important;
  }
  .info-time {
    font-size: 26px !important;
  }
  .chat-text {
    font-size: 33px !important;
  }
}
@media screen and (min-width: 2500px) {
  .container11 {
    zoom: 1.5;
  }
  .inputs {
    zoom: 1.5;
  }
  .btn1 {
    zoom: 1.5;
    top: 130% !important;
  }
  .text1 {
    zoom: 1.5;
  }
}
.ml1 {
  margin-left: 1%;
}

.leftbottom {
  width: 100%;
  height: 29%;
  background: url("../assets/bedroom/bottom.png") no-repeat;
  background-size: 100% 100%;
  margin-top: 1%;
}
.commontitle {
  width: 100%;
  height: 9%;
  display: flex;
  align-items: center;
  padding-left: 1%;
  position: relative;
  padding-top: 1%;
}

.commontitle1 {
  width: 100%;
  height: 16%;
  display: flex;
  align-items: center;
  padding-left: 5%;
  position: relative;
  top: -0.2%;
}

.commontitle2 {
  width: 100%;
  height: 12%;
  display: flex;
  align-items: center;
  padding-left: 5%;
  position: relative;
}
@keyframes rotate {
    from {
        transform: rotate(0deg);
    }
    to {
        transform: rotate(360deg);
    }
}
.rotate-img {
    animation: rotate 5s infinite linear; /* 实现旋转动画效果 */
}
</style>

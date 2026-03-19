<template>
  <div class="page2" @click='jumphome'>
    <div class="header" :class="{ bg1: $route.query.type == '415', bg2: $route.query.type == '303' }">
      <div
        class="selectRange"
        style="position: absolute; left: 1%; top: 5%"
      ></div>
      <div class="leftrange">
        <img
          src="~@/assets/home/backhome.png"
          style="cursor: pointer; position: relative; z-index: 999"
          @click="backhome"
        />
        <img
          src="~@/assets/home/back.png"
          style="cursor: pointer; position: relative; z-index: 999"
          @click="history"
        />
      </div>
      <div class="header-title" style="font-size: 32px"></div>
      <div class="selectRange">
        <iframe
          scrolling="no"
          src="https://tianqiapi.com/api.php?style=ty&skin=pitaya&city=温州&color=63C5DA&fontsize=30"
          frameborder="0"
          width="350"
          height="75"
          allowtransparency="true"
        ></iframe>
      </div>
      <div class="righttq">
        <div class="span50">湿度:{{ weathy.humidity }}</div>
        <div class="span50">空气指数:{{ weathy.air }}</div>
      </div>
    </div>
    <img
      src="~@/assets/images/screen/大屏圆圈.png"
      style="width: auto; height: 60%; position: absolute; top: 20%; left: 37%"
    />
    <div class="left1">
      <div class="ryhdzt">
        <div class="titled">
          <img
            src="~@/assets/images/screen/titled.png"
            style="
              width: auto;
              height: 79px;
              margin-left: -2px;
              margin-top: -2%;
            "
          />
          <div
            style="
              position: absolute;
              top: 4px;
              left: 4%;
              font-size: 28px;
              color: #fff;
            "
          >
            人员活动状态
          </div>
          <div class="left">
            <div class="chart-100">
              <div
                class="device"
                style="
                  overflow: hidden;
                  text-overflow: ellipsis;
                  white-space: nowrap;
                "
              >
                <div class="top">
                  <div class="span50">
                    人体存在状态：
                    <span
                      class="zt"
                      v-if="cbwifi[0].value == 'presence'"
                    ></span>
                    <span
                      v-if="cbwifi[0].value == 'presence'"
                      style="margin-left: 10px"
                      >有人</span
                    >
                    <span
                      class="zt"
                      v-if="cbwifi[0].value != 'presence'"
                      style="background: red"
                    ></span
                    ><span
                      v-if="cbwifi[0].value != 'presence'"
                      style="margin-left: 10px"
                      >无人</span
                    >
                  </div>
                  <div class="span50">
                    体动值：
                    <span>{{ cbwifi[8].value }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      <div class="snhjzs">
        <div class="titled">
          <img
            src="~@/assets/images/screen/titled.png"
            style="
              width: auto;
              height: 79px;
              margin-top: -2%;
              margin-left: -2px;
            "
          />
          <div
            style="
              position: absolute;
              top: 4px;
              left: 4%;
              font-size: 28px;
              color: #fff;
            "
          >
            室内环境指数
          </div>
          <div class="left">
            <div class="chart-100">
              <div
                class="device"
                style="
                  overflow: hidden;
                  text-overflow: ellipsis;
                  white-space: nowrap;
                "
              >
                <div class="top" style="margin-top: -1%">
                  <div class="span50">
                    PM2.5:<span> {{deviceInfo.pm25}}</span
                    >ug/m³
                  </div>
                  <div class="span50" style="position: relative">
                    tVOC:<span>{{deviceInfo.tvoc}}</span
                    >ppm
                  </div>
                </div>
                <div class="top" style="margin-top: 1%">
                  <div class="span50">
                    温度: {{deviceInfo.temperature}}°C
                  </div>
                  <div class="span50">
                    湿度:{{deviceInfo.humidity}}%RH
                  </div>
                </div>
                <div class="top" style="margin-top: 1%">
                  <div class="span50">
                    二氧化碳浓度:<span>{{deviceInfo.co2}}</span
                    >ppm
                  </div>
                  <div class="span50">甲醛浓度:{{deviceInfo.formaldehyde}}ppm</div>
                </div>
                <!-- <div class="top" style="justify-content: start; margin-top: 1%">
                  <div class="span50">新风系统换气次数:0.8次/小时</div>
                </div> -->
              </div>
            </div>
          </div>
        </div>
      </div>
      <div class="jksp">
        <div style="width: 100%; height: 100%">
          <div id="videocontainer5" style="width: 100%; height: 100%">
            <div
              style="
                width: 100%;
                height: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
              "
            >
              <div id="video5" v-if="$route.query.type != '415'">
                <div id="video-container5"></div>
              </div>
              <!-- <video id="videoElement" controls autoplay muted style="width:95%;height:95%" v-if="$route.query.type != '415'&&$route.query.type != '303'">
              </video> -->
              <div
                id="video5"
                v-if="$route.query.type == '415'"
                style="font-size: 2.6em; color: #fff"
              >
                暂未接入视频
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="center1">
      <div class="aaa">
        <div
          class="btmcenter"
          style="position: relative; background: rgb(13, 29, 77)"
        >
          <div style="width: 100%; height: auto; position: relative">
            <img
              src="~@/assets/images/415.png"
              style="
                height: 100%;
                width: 100%;
                cursor: pointer;
                position: relative;
                z-index: 999999;
              "
              v-if="jumpTitle == '415'"
            />
            <img
              src="~@/assets/images/303.png"
              style="
                height: 100%;
                width: 100%;
                cursor: pointer;
                position: relative;
                z-index: 99999;
              "
              v-if="jumpTitle == '303'"
            />
            <img
              src="~@/assets/images/22.png"
              style="height: 100%; width: 100%; cursor: pointer"
              v-if="jumpTitle == '卧室'"
            />
            <img
              src="~@/assets/images/44.png"
              style="height: 100%; width: 100%; cursor: pointer"
              v-if="jumpTitle == '书房'"
            />
            <img
              src="~@/assets/images/33.png"
              style="height: 100%; width: 100%; cursor: pointer"
              v-if="jumpTitle == '大厅'"
            />
            <img
              src="~@/assets/images/11.png"
              style="height: 100%; width: 100%; cursor: pointer"
              v-if="jumpTitle == '玄关'"
            />
            <img
              src="~@/assets/images/55.png"
              style="height: 100%; width: 100%; cursor: pointer"
              v-if="jumpTitle == '客厅'"
            />
            <div
              style="
                position: absolute;
                display: flex;
                width: 100%;
                height: 100%;
                left: 0;
                top: 0;
                z-index: 99;
                cursor: pointer;
              "
            >
              <div style="width: 36%; height: 100%; position: absolute">
                <div
                  style="width: 100%; height: 58%; cursor: pointer"
                  @click="jump('卧室')"
                ></div>
                <div
                  style="width: 100%; height: 42%; cursor: pointer"
                  @click="jump('书房')"
                ></div>
              </div>
              <div
                style="
                  width: 31%;
                  height: 100%;
                  position: absolute;
                  left: 36%;
                  cursor: pointer;
                "
              >
                <div
                  style="width: 100%; height: 58%; cursor: pointer"
                  @click="jump('玄关')"
                ></div>
                <div
                  style="width: 100%; height: 42%; cursor: pointer"
                  @click="jump('客厅')"
                ></div>
              </div>
              <div
                style="
                  width: 32%;
                  height: 100%;
                  position: absolute;
                  left: 67%;
                  cursor: pointer;
                "
                @click="jump('大厅')"
              ></div>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="right1">
      <div class="ryhdzt">
        <div class="titled">
          <img
            src="~@/assets/images/screen/titled.png"
            style="
              width: auto;
              height: 79px;
              margin-left: -2px;
              margin-top: -2%;
            "
          />
          <div
            style="
              position: absolute;
              top: 4px;
              left: 4%;
              font-size: 28px;
              color: #fff;
            "
          >
            设备名称
          </div>
          <div class="left">
            <div class="chart-100">
              <div
                class="device"
                style="
                  overflow: hidden;
                  text-overflow: ellipsis;
                  white-space: nowrap;
                "
              >
                <div class="top">
                  <div class="span100">上下层空气交替消毒设备</div>
                </div>
                <div style="font-size: 1.3em; color: #fff; margin-left: 15%">
                  (Hybrid-Hex20W6)
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      <div class="rt1">
        <div class="titled">
          <img
            src="~@/assets/images/screen/titled.png"
            style="
              width: auto;
              margin-left: -2px;
              height: 79px;
              margin-top: -2%;
            "
          />
          <div
            style="
              position: absolute;
              top: 4px;
              left: 4%;
              font-size: 28px;
              color: #fff;
            "
          >
            紫外消杀状态
          </div>
          <div class="left">
            <!-- 大厅 卧室 -->
            <div class="chart-100">
              <div
                class="device"
                style="
                  overflow: hidden;
                  text-overflow: ellipsis;
                  white-space: nowrap;
                "
              >
                <div class="top" style="margin-top: -1%">
                  <div class="span100">
                    设备紫外线强度:
                    <span
                      class="zt"
                      v-if="!devicestatus[15].value"
                      style="margin-left: 10px; background: green"
                    ></span>
                    <span
                      v-if="!devicestatus[15].value"
                      style="margin-left: 10px"
                      >无</span
                    >
                    <span
                      class="zt"
                      v-if="devicestatus[15].value"
                      style="margin-left: 10px; background: purple"
                    ></span>
                    <span
                      v-if="devicestatus[15].value"
                      style="margin-left: 10px"
                      >中</span
                    >
                  </div>
                </div>
                <div class="top" style="margin-top: 1%">
                  <div class="span100">
                    总消杀工作时长:
                    <span style="margin-left: 10px">{{
                      devicestatus[12].value > devicestatus[16].value
                        ? toHoursAndMinutes(devicestatus[12].value)
                        : toHoursAndMinutes(devicestatus[16].value)
                    }}</span>
                  </div>
                </div>
                <div class="top" style="margin-top: 1%">
                  <div class="span100">
                    总消杀剂量:
                    <span style="margin-left: 10px">{{ virdis }} (mJ/cm²)</span>
                  </div>
                </div>
                <div class="top" style="margin-top: 1%">
                  <div class="span100">
                    定时:
                    <span style="margin-left: 10px">上层:</span>
                    <span style="margin-left: 10px">{{
                      toHoursAndMinutes(devicestatus[9].value)
                    }}</span>
                    <span style="margin-left: 12%">下层:</span>
                    <span style="margin-left: 10px">{{
                      toHoursAndMinutes(devicestatus[19].value)
                    }}</span>
                  </div>
                </div>
              </div>
            </div>
            <!--  -->
          </div>
        </div>
      </div>
      <div class="rt2">
        <div class="titled">
          <img
            src="~@/assets/images/screen/titled.png"
            style="
              width: auto;
              height: 79px;
              margin-top: -2%;
              margin-left: -2px;
            "
          />
          <div
            style="
              position: absolute;
              top: 4px;
              left: 4%;
              font-size: 28px;
              color: #fff;
            "
          >
            紫外工作参数
          </div>
          <div class="left">
            <div class="chart-100">
              <div
                class="device"
                style="
                  overflow: hidden;
                  text-overflow: ellipsis;
                  white-space: nowrap;
                "
              >
                <div class="top" style="margin-top: -1%">
                  <div class="span100">
                    设备运行模式：
                    <span>上层:</span>
                    <span
                      class="zt"
                      v-if="devicestatus[0].value"
                      style="margin-left: 10px"
                    ></span>
                    <span
                      v-if="devicestatus[0].value"
                      style="margin-left: 10px; color: #fff"
                      >ON</span
                    >
                    <span
                      class="zt"
                      v-if="!devicestatus[0].value"
                      style="margin-left: 10px; background: red"
                    ></span>
                    <span
                      v-if="!devicestatus[0].value"
                      style="margin-left: 10px"
                      >OFF</span
                    >
                    <span style="margin-left: 5%">下层:</span>
                    <span
                      class="zt"
                      v-if="devicestatus[15].value"
                      style="margin-left: 10px"
                    ></span>
                    <span
                      v-if="devicestatus[15].value"
                      style="margin-left: 10px; color: #fff"
                      >ON</span
                    >
                    <span
                      class="zt"
                      v-if="!devicestatus[15].value"
                      style="margin-left: 10px; background: red"
                    ></span>
                    <span
                      v-if="!devicestatus[15].value"
                      style="margin-left: 10px"
                      >OFF</span
                    >
                  </div>
                </div>
                <div class="top" style="margin-top: 1%; white-space: nowrap">
                  <div class="span100">
                    上层光功率密度:
                    <span style="color: #fff" v-if="devicestatus[0].value">{{
                      (Math.random() * (20.3 - 18.3 + 1) + 18.3).toFixed(1)
                    }}</span>
                    <span v-else>0</span>
                    μW/cm²
                  </div>
                </div>
                <div class="top" style="margin-top: 1%; white-space: nowrap">
                  <div class="span100">
                    下层光功率密度:
                    <span style="color: #fff" v-if="devicestatus[15].value">{{
                      (Math.random() * (60.7 - 58.7 + 1) + 58.7).toFixed(1)
                    }}</span>
                    <span v-else>0</span>
                    μW/cm²
                  </div>
                </div>
                <div class="top" style="margin-top: 1%">
                  <div class="span100">
                    设备工作温度:
                    <span
                      v-if="!devicestatus[0].value && !devicestatus[15].value"
                    >
                      {{ Math.floor(Math.random() * (35 - 33 + 1)) + 33 }}°C
                    </span>
                    <span v-else>
                      {{ Math.floor(Math.random() * (60 - 55 + 1)) + 55 }}°C
                    </span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      <div class="rt3">
        <div class="titled">
          <img
            src="~@/assets/images/screen/titled.png"
            style="
              width: auto;
              height: 79px;
              margin-top: -2%;
              margin-left: -2px;
            "
          />
          <div
            style="
              position: absolute;
              top: 4px;
              left: 4%;
              font-size: 28px;
              color: #fff;
            "
          >
            紫外消杀统计
          </div>
          <div style="position: relative; width: 100%; height: 100%">
            <div
              class="two1"
              style="
                position: absolute;
                font-size: 1.4em;
                left: 2%;
                top: 40%;
                color: #63c5da;
                z-index: 9999;
              "
            >
              消杀剂量
            </div>
            <div
              style="
                position: absolute;
                font-size: 1.4em;
                bottom: 13%;
                right: 1%;
                color: #63c5da;
                z-index: 9999;
              "
            >
              （日期）
            </div>
            <span
              style="
                color: #fff;
                position: absolute;
                right: 5%;
                top: 3%;
                font-size: 1.8em;
                font-weight: 700;
                z-index: 999;
              "
              >消杀率：99.9%</span
            >
            <div style="width: 100%; height: 90%; margin-top: -8%">
              <bar-chart
                ref="chart3"
                id="left_3"
                :config="configData2"
              ></bar-chart>
            </div>
          </div>
        </div>
      </div>
    </div>
    <audio muted controls ref="audio" class="aud" v-show="false">
      <source :src="mp3url" />
    </audio>
  </div>
</template>

<script>
import flvjs from "flv.js";
import "./home/ezuikit.js";
import axios from 'axios'
import qs from 'qs'
import {getDeviceDtl} from '@/api/login'
const areaChart = () => import("./components/areaChart");
const radarChart = () => import("./components/radar");
const barChart = () => import("./components/page2/barChart");
const doubleBarChart = () => import("./components/page2/doubleBarChart");
const singleAreaChart = () => import("./components/page2/singleAreaChart");

const threeBarChart = () => import("./components/page2/threeBarChart");
const pieChart = () => import("./components/page2/pieChart");
const doubleBars = () => import("./components/page2/doubleBars");
import TtsRecorder from "../../views/error/js/audio.js";
const ttsRecorder = new TtsRecorder();
import {gethuanjing} from '@/api/login'
export default {
  name: "page2",
  props: ["selectRangeDate"],
  components: {
    areaChart,
    radarChart,
    barChart,
    doubleBarChart,
    singleAreaChart,
    // doubleLine,
    threeBarChart,
    pieChart,
    doubleBars,
  },
  data() {
    return {
      everyPer: 0,
      xOffset: 0,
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
      ],
      circle: {
        x: 250,
        y: 250,
        radius: 218,
      },
      akzs: "98%",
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
      title: [
        "室内二氧化碳浓度632PPM",
        "室内温度24度",
        "室内湿度:55%",
        "室内甲醛浓度:20PPM",
        "设备运行时长5:20",
        "累计UV消杀剂量(55mJ/cm²)",
      ],
      virdis: 0,
      cnfigData1: {
        color: "#5CB1C1",
        name: ["°C", "%"],
        data: [
          {
            name: "温度",
            color: ["#4399ff", "#6e5eff"],
            data: [20, 24, 23, 21, 20, 19, 24],
            type: "line",
          },
          {
            name: "湿度",
            color: ["#48cefd", "#5356f1"],
            data: [50, 45, 61, 52, 54, 57, 52],
            type: "line",
          },
        ],
      },
      configData2: {
        data: [213, 190, 137, 99, 63, 196, 248, 212, 248, 112],
      },
      deviceInfo:{
        co2:0,
        humidity:0,
        pm25:0,
        temperature:0,
        tvoc:0,
        formaldehyde:0
      },
      chatRadarData: {
        title: "各部门聊天对比",
        position: ["center", "85%"],
        center: ["50%", "50%"],
        indicator: [
          { text: "一部" },
          { text: "二部" },
          { text: "三部" },
          { text: "四部" },
          { text: "五部" },
          { text: "六部" },
        ],
        data: [
          {
            name: "聊天次数",
            color: "#0DF5F8",
            value: [100, 8, 0.4, -80, 2000, 332],
          },
          {
            name: "聊天人数",
            color: "#7921AD",
            value: [60, 5, 0.3, -100, 1500, 221],
          },
        ],
      },
      officeRadarData: {
        title: "各部门办公时长对比",
        position: ["center", "85%"],
        center: ["50%", "50%"],
        indicator: [
          { text: "一部" },
          { text: "二部" },
          { text: "三部" },
          { text: "四部" },
          { text: "五部" },
          { text: "六部" },
        ],
        data: [
          {
            name: "消杀剂量",
            color: "#55D35B",
            value: [20, 24, 26, 24, 29, 33, 24, 30, 22, 32, 23, 24],
          },
        ],
      },
      friendRadarData: {
        title: "各部门好友数量对比",
        position: ["center", "85%"],
        center: ["50%", "50%"],
        indicator: [
          { text: "一部" },
          { text: "二部" },
          { text: "三部" },
          { text: "四部" },
          { text: "五部" },
          { text: "六部" },
        ],
        data: [
          {
            name: "好友总数",
            color: "#FA8486",
            value: [100, 8, 0.4, -80, 2000, 332],
          },
        ],
      },
      momentsRadarData: {
        // title: '各时间段二氧化碳浓度',
        position: ["center", "85%"],
        center: ["50%", "50%"],
        indicator: [
          { text: "1点" },
          { text: "2点" },
          { text: "3点" },
          { text: "4点" },
          { text: "5点" },
          { text: "6点" },
          { text: "7点" },
          { text: "8点" },
          { text: "9点" },
          { text: "10点" },
          { text: "11点" },
          { text: "12点" },
        ],
        data: [
          {
            name: "二氧化碳浓度(PPM)",
            color: "#D91748",
            value: [552, 632, 523, 589, 632, 652, 543, 524, 678, 541, 654, 543],
          },
        ],
      },
      warea: { x: 250, y: 250, max: 700 },
      dots: [],
      resizeFn: null,
      animationFrame1: null,
      animationFrame2: null,
      deviceid: "",
      player: null,
      playerurl: "",
      centerBox: {
        width: 0,
        height: 0,
      },
      weathy: {},
      token: "",
      videotoken: "",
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
      timer: null,
      timer1: null,
      timer2: null,
      timer3: null,
      jumpTitle: "大厅",
      presenceState: "",
      mp3url: "",
    };
  },
  watch: {
    presenceState: {
      handler(newVal, oldVal) {
        // if(newVal=='presence'){
        //   // 播放语音
        //   let music1 = new Audio(); //建立一个music1对象
        //   music1 = require("./volice.mp3");//通过require引入音频
        //   this.$refs.audio.src = music1;//此处的audio为代码ref="audio"中的audio
        //   this.$refs.audio.play();//play()为播放函数
        // }else{
        //  if(this.$refs.audio){
        //   this.$refs.audio.pause();
        //  }
        //   // 停止语音
        // }
      },
      deep: true,
      immediate: true,
    },
  },
  methods: {
    history() {
      this.$router.push("/home1");
    },
    backhome() {
      this.$router.push("/index");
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
    drawDot() {
      let canvas = document.getElementById("dot");
      canvas.width = document.querySelector("#circlePie").offsetWidth;
      canvas.height = document.querySelector("#circlePie").offsetHeight;
      let ctx = canvas.getContext("2d");
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      // 将鼠标坐标添加进去，产生一个用于比对距离的点数组
      let ndots = [this.warea].concat(this.dots);
      this.dots.forEach((dot) => {
        // 粒子位移
        dot.x += dot.xa;
        dot.y += dot.ya;
        // 遇到边界将加速度反向
        dot.xa *= dot.x > canvas.width || dot.x < 0 ? -1 : 1;
        dot.ya *= dot.y > canvas.height || dot.y < 0 ? -1 : 1;
        // 绘制点
        ctx.fillStyle = "#ffffff";
        ctx.beginPath();
        ctx.arc(dot.x - 0.5, dot.y - 0.5, 2, 0, 2 * Math.PI, true);
        ctx.closePath();
        ctx.fill();
        // 循环比对粒子间的距离
        for (let i = 0; i < ndots.length; i++) {
          let d2 = ndots[i];
          if (dot === d2 || d2.x === null || d2.y === null) continue;
          let xc = dot.x - d2.x;
          let yc = dot.y - d2.y;
          // 两个粒子之间的距离
          let dis = Math.sqrt(xc * xc + yc * yc);
          // 距离比
          let ratio;
          // 如果两个粒子之间的距离小于粒子对象的max值，则在两个粒子间画线
          if (dis < d2.max) {
            // 计算距离比
            ratio = (d2.max - dis) / d2.max;
            // 画线
            ctx.beginPath();
            ctx.lineWidth = ratio / 2;
            if (d2 === this.warea) {
              ctx.strokeStyle = "rgba(255,255,255,0)";
            } else {
              // 距离变大 连线颜色变浅
              ctx.strokeStyle = "rgba(255,255,255," + (ratio + 0.2) + ")";
            }
            ctx.moveTo(dot.x, dot.y);
            ctx.lineTo(d2.x, d2.y);
            ctx.stroke();
          }
        }
        // 将已经计算过的粒子从数组中删除
        ndots.splice(ndots.indexOf(dot), 1);
      });
      this.animationFrame1 = window.requestAnimationFrame(this.drawDot);
    },
    toHoursAndMinutes(totalMinutes) {
      const hours = Math.floor(totalMinutes / 60);
      const minutes = totalMinutes % 60;
      return `${hours}h${minutes > 0 ? ` ${minutes}m` : ""}`;
    },
    rads(x) {
      // 弧度转换
      return (Math.PI * x) / 180;
    },
    act() {
      //清空画布
      const canvas = document.querySelector("#main");
      canvas.style.width = this.centerBox.height + "px";
      canvas.style.height = this.centerBox.height + "px";
      const context = canvas.getContext("2d");
      context.clearRect(0, 0, canvas.width, canvas.height);
      this.drawPie(this.everyPer, context);
      //   this.animationFrame2 = window.requestAnimationFrame(this.act);
      this.everyPer += Math.PI / 180;
      let speed = 0.07; //波浪速度，数越大速度越快
      this.xOffset += speed;
    },
    drawPie(everyPer, context, item) {
      context.save();
      context.fillStyle = "rgba(18,55,88,.2)";
      context.beginPath();
      context.arc(this.circle.x, this.circle.y, 245, 0, 2 * Math.PI, true);
      context.closePath();
      context.fill();
      context.restore();

      //外圆
      context.save();
      context.shadowBlur = 50;
      context.shadowColor = "#123959";
      context.fillStyle = "#080D27";
      context.beginPath();
      context.arc(this.circle.x, this.circle.y, 235, 0, 2 * Math.PI, true);
      context.closePath();
      context.fill();
      context.restore();
      this.title = [
        `室内二氧化碳浓度${this.devicesInfo.co2.value}PPM`,
        `室内温度:${this.devicesInfo.temperature.value.toFixed(0)}度`,
        `室内湿度:${this.devicesInfo.humidity.value.toFixed(0)}%`,
        `室内甲醛浓度:${this.devicesInfo.pm25.value}PPM`,
        "设备运行时长5:20",
        "累计UV消杀剂量(55mJ/cm²)",
      ];
      for (let i = 0; i < this.title.length; i++) {
        //绘制文字。
        context.save();
        // 画文字
        this.drawCircularText(
          this.circle,
          this.title[i],
          this.rads(i * 60 - 105),
          this.rads(i * 61 - 70),
          i,
          context
        );
        context.restore();
      }
      // 旋转小球
      let x = 240 * Math.cos(everyPer);
      let y = 240 * Math.sin(everyPer);
      context.save();
      context.fillStyle = "rgb(56,252,253)";
      context.shadowBlur = 80;
      context.shadowColor = "#39E9EE";
      context.translate(this.circle.x, this.circle.y);
      context.beginPath();
      context.arc(x, y, 5, 0, 2 * Math.PI);
      context.arc(-x, -y, 5, 0, 2 * Math.PI);
      context.closePath();
      context.fill();
      context.restore();
      //
      context.save();
      context.fillStyle = "#153776";
      context.beginPath();
      context.arc(this.circle.x, this.circle.y, 200, 0, 2 * Math.PI, true);
      context.closePath();
      context.fill();

      context.fillStyle = "#121535";
      context.beginPath();
      context.arc(this.circle.x, this.circle.y, 190, 0, 2 * Math.PI, true);
      context.closePath();
      context.fill();
      //内圆
      let nowRange = 96;
      if (item == "玄关") {
        nowRange = 98;
      } else if (item == "卧室") {
        nowRange = 99;
      } else if (item == "书房") {
        nowRange = 97;
      }
      context.save();
      this.drawCircle(context);
      this.drawSin(this.xOffset, context, nowRange);
      this.drawText(context, nowRange);
      context.restore();
      for (let i = 0; i < 6; i++) {
        //绘制刻度。
        context.save();
        context.translate(this.circle.x, this.circle.y);
        context.rotate(-Math.PI / 2 + Math.PI / 6 + (i * Math.PI) / 3); //旋转坐标轴。坐标轴x的正方形从 向上开始算起
        context.beginPath();
        context.moveTo(190, 0);
        context.lineTo(200, 0);
        context.lineWidth = 4;
        context.strokeStyle = "#0A122D";
        context.stroke();
        context.closePath();
        context.restore();
      }
    },
    gettq() {
      this.$http({
        url: "https://www.tianqiapi.com/free/day?appid=69948767&appsecret=Xt6R94SY&city=温州",
      }).then(
        (res) => {
          this.weathy = res.data;
        },
        (err) => {
          // console.log("err", err);
        }
      );
    },
    getdeviceinfo() {
      if (this.jumpTitle == "大厅") {
        this.deviceid = "6c5a24bc71d45b0595ybkz";
      } else if (this.jumpTitle == "玄关" || this.jumpTitle == "客厅") {
        this.deviceid = "6cc6526bca32cc67cfvycw";
      } else if (this.jumpTitle == "卧室" || this.jumpTitle == "书房") {
        this.deviceid = "6ce08ad85fe4d48c2acclr";
      } else if (this.jumpTitle == "303") {
        this.deviceid = "6c5a24bc71d45b0595ybkz";
        // this.deviceid = "6c87ec8be1d3f73793x4v8";
      } else if (this.jumpTitle == "415") {
        this.deviceid = "6c5a24bc71d45b0595ybkz";
        // this.deviceid = "6cad9f1472a3fa8a05y9yq";
      }
      getDeviceDtl(this.deviceid).then((res) => {
          this.devicestatus = res
          this.virdis =
            (this.devicestatus[12].value * 60 * 19.3) / 1000 +
            (this.devicestatus[16].value * 60 * 59.7) / 1000;
          this.virdis = this.virdis.toFixed(2);
        });
    },
    jumphome(){
      this.$router.push('/index')
    },
    getleftfk() {
      // 获取左侧
      getDeviceDtl('6c7fb2958b1f28c16ccyyz').then((res) => {
        console.log(res)
          this.cbwifi = res
          this.presenceState = this.cbwifi[0].value;
          // this.volice()
        });
    },
    drawCircle(ctx) {
      // 画圆 中心圆
      ctx.beginPath();
      ctx.fillStyle = "#209ADF";
      ctx.arc(this.circle.x, this.circle.y, 120, 0, 2 * Math.PI);
      ctx.fill();
      ctx.beginPath();
      ctx.arc(this.circle.x, this.circle.y, 120, 0, 2 * Math.PI);
      ctx.clip();
    },
    jump(item) {
      this.jumpTitle = item;
      this.$emit("titlechange", this.jumpTitle);
      // this.getVideoinline(this.jumpTitle)
      this.getleftfk();
      this.getdeviceinfo();
      this.videoplay();

      // 紫外消杀状态
      setTimeout(() => {
        this.$refs.chart3.changeData(this.jumpTitle);
      }, 500);
      this.akzs = Math.floor(Math.random() * (100 - 97) + 97) + "%";
    },
    volice() {},
    drawSin(xOffset, ctx, nowRange) {
      //画sin 曲线函数
      let mW = 240;
      let mH = 240;
      let sX = 0;
      let axisLength = mW; //轴长
      let waveWidth = 0.04; //波浪宽度,数越小越宽
      let waveHeight = 12; //波浪高度,数越大越高
      ctx.save();
      ctx.translate(130, 130);
      let points = []; //用于存放绘制Sin曲线的点
      ctx.beginPath();
      //在整个轴长上取点
      for (let x = sX; x < sX + axisLength; x += 20 / axisLength) {
        //此处坐标(x,y)的取点，依靠公式 “振幅高*sin(x*振幅宽 + 振幅偏移量)”
        let y = -Math.sin((sX + x) * waveWidth + xOffset);
        let dY = mH * (1 - nowRange / 100);
        points.push([x, dY, dY + y * waveHeight]);
        ctx.lineTo(x, dY + y * waveHeight);
      }
      //封闭路径
      ctx.lineTo(axisLength, mH);
      ctx.lineTo(sX, mH);
      ctx.lineTo(points[0][0], points[0][1]);
      ctx.fillStyle = "#2C50B1";
      ctx.fill();

      ctx.restore();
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
          this.timer2 = setInterval(() => {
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
    videoplay() {
      //  if(window.player5){
      //     window.player5.stop()
      //     window.player5 = null
      // }
      var div = document.getElementById("videocontainer5");
      var w = div.offsetWidth - 10; // 返回元素的总宽度
      var h = div.offsetHeight + 40; // 返回元素的总高度
      let jumpTitle;
      if (this.jumpTitle == "大厅") {
        jumpTitle = "L22991174";
      } else if (this.jumpTitle == "玄关" || this.jumpTitle == "客厅") {
        // jumpTitle = 'L17086841'
        jumpTitle = "L25789467";
      } else if (this.jumpTitle == "卧室" || this.jumpTitle == "书房") {
        jumpTitle = "L23189967";
      } else if (this.jumpTitle == "303") {
        jumpTitle = "L17086841";
      }
      var player5 = new EZUIKit.EZUIKitPlayer({
        id: "video-container5", // 视频容器ID
        accessToken: this.videotoken,
        url: `ezopen://open.ys7.com/${jumpTitle}/1.live`,
        template: "9bde5a98ad2d43308028d7e9bede4dca",
        //plugin: ['talk'], // 加载插件，talk-对讲
        width: w,
        height: h,
      });
      window.player5 = player5;
    },
    // 获取视频token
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
          this.videoplay();
        });
    },
    // 中心显示文字
    drawText(ctx, nowRange) {
      ctx.save();
      ctx.translate(130, 130);
      let size = 50;
      ctx.font = size + "px Microsoft Yahei";
      ctx.textAlign = "center";
      ctx.fillStyle = "#95EFFF";
      ctx.fillText(nowRange + "%", 120, 120 - size / 2);
      ctx.restore();
      ctx.save();
      size = 25;
      ctx.translate(130, 130);
      ctx.font = size + "px Microsoft Yahei";
      ctx.textAlign = "center";
      ctx.fillStyle = "#95EFFF";
      ctx.fillText("安康指数", 120, 120 + size);
      ctx.restore();
    },
    getVideoinline(item) {
      let ip, password;
      if (this.jumpTitle == "大厅") {
        ip = "http://localhost:8083";
        password = "QVRCQA";
      } else if (this.jumpTitle == "玄关" || this.jumpTitle == "客厅") {
        ip = "http://localhost:8083";
        password = "PGHSAZ";
      } else if (this.jumpTitle == "卧室" || this.jumpTitle == "书房") {
        ip = "http://localhost:8083";
        password = "NAGWZQ";
      }

      this.$http
        .post("http://localhost:8083/camera/cameras", {
          ip: ip,
          username: "admin",
          password: password,
          channel: "1",
          stream: "main",
        })
        .then((res) => {
          this.playerurl = res.data.url;
          this.videoplayer();
        });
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
    videoplayer() {
      var videoElement = document.getElementById("videoElement");
      this.flvPlayer = flvjs.createPlayer({
        type: "flv",
        isLive: true,
        hasAudio: false,
        url: this.playerurl,
      });
      this.flvPlayer.attachMediaElement(videoElement);
      this.flvPlayer.load();
      this.flvPlayer.play();
    },
    // 旋转的文字
    drawCircularText(s, string, startAngle, endAngle, n, context) {
      let radius = s.radius, // 文字环绕的中心圆半径
        angleDecrement, // 一个文字所占的角度
        angle = parseFloat(startAngle), // 文字的起始角度
        index = 0, // 文字的索引值
        character; // 当前要画的文字
      let arr = string.split(":");
      context.save();
      context.fillStyle = "#fff";
      context.font = "14px 微软雅黑 ";
      context.textAlign = "center";
      context.textBaseline = "middle";
      if (n < 2 || n === 5) {
        // 上三个不需要反转的文字
        while (index < string.length) {
          character = string.charAt(index);
          if (arr[0].indexOf(character) >= 0) {
            if (arr[0].length > 6) {
              angleDecrement = (startAngle - endAngle) / (string.length - 3);
            } else {
              angleDecrement = (startAngle - endAngle) / (string.length - 1);
            }
          } else {
            angleDecrement = (startAngle - endAngle) / (string.length + 6);
          }
          context.save();
          context.beginPath();
          context.translate(
            s.x + Math.cos(angle) * radius,
            s.y + Math.sin(angle) * radius
          );
          context.rotate(Math.PI / 2 + angle);
          context.fillText(character, 0, 0);
          angle -= angleDecrement;
          index++;
          context.restore();
        }
      } else {
        // 下面三个需要反转的文字
        while (index < string.length) {
          character = string.split("").reverse().join("").charAt(index); // 字符串反转
          if (arr[1].indexOf(character) >= 0) {
            angleDecrement = (startAngle - endAngle) / (string.length + 6);
          } else {
            if (arr[0].length > 6) {
              angleDecrement = (startAngle - endAngle) / (string.length - 3);
            } else {
              angleDecrement = (startAngle - endAngle) / (string.length - 1);
            }
          }
          context.save();
          context.beginPath();
          context.translate(
            s.x + Math.cos(angle) * radius,
            s.y + Math.sin(angle) * radius
          );
          context.rotate(-Math.PI / 2 + angle); // 旋转文字
          context.fillText(character, 0, 0);
          angle -= angleDecrement;
          index++;
          context.restore();
        }
      }
      context.restore();
    },
  },
  mounted() {
    this.getwebSocket()
    this.getwebSocket1()
    if (this.$route.query.type) {
      this.jump(this.$route.query.type);
    }
    console.log(window.polayer5)
    if (window.player5) {
      // window.player5.stop()
      window.player5 = null
    }
    this.gethj();
    this.getdeviceinfo();
    this.getleftfk();
    this.timer1 = setInterval(() => {
      this.getleftfk();
    }, 5000);
    this.timer2 = setInterval(() => {
      this.getdeviceinfo();
    }, 5000);
    this.timer = setInterval(() => {
      this.gettq();
    }, 60 * 60 * 1000);
    for (let i = 0; i < 10; i++) {
      // 随机200个运动的圆点
      let x = Math.random() * this.centerBox.width; // 随机的x偏移量
      let y = Math.random() * this.centerBox.height; // 随机y轴偏移量
      let xa = Math.random() * 2 - 1; // x轴运动速度
      let ya = Math.random() * 2 - 1; // y轴运动速度
      this.dots.push({
        x: x,
        y: y,
        xa: xa,
        ya: ya,
        // 两个圆点之间需要连线的距离
        max: 40,
      });
    }
    setTimeout(()=>{
      this.getvideotoken();

    },1000)
  },
  beforeDestroy() {
    // 播放器存在清除播放器
    if (this.player) {
      this.player.destroy();
    }
    // window.removeEventListener("resize", this.resizeFn);
    window.cancelAnimationFrame(this.animationFrame1);
    window.cancelAnimationFrame(this.animationFrame2);
    clearInterval(this.timer2);
    clearInterval(this.timer);
    clearInterval(this.timer1);

    clearInterval(this.timer3);
    this.timer = null;
    this.timer1 = null;
    this.timer2 = null;
    this.timer3 = null;
    // if (window.player5) {
    //   window.player5.stop()
    //   window.player5 = null
    // }
  },
};
</script>
<style>
#video-container5-headControl {
  display: none !important;
}
</style>
<style lang="scss" scoped>
* {
  font-family: "shishangheiti" !important;
}
.videolist {
  height: 100%;
  background: url("~@/assets/images/screen/1111.png") no-repeat;
  background-size: 100% auto;
  position: relative;
  /* padding-top:3%; */
}

.videolist1 {
  background: url("~@/assets/images/screen/室内监控.png") no-repeat !important;
  background-size: 110% auto !important;
}

.videolist2 {
  background: url("~@/assets/images/screen/消杀统计.png") no-repeat !important;
  background-size: 110% auto !important;
}

.page2 {
  height: 100%;
  width: 100%;
  padding: 100px 20px 20px 20px;
  /* background: #03044a; */
  background: url("~@/assets/images/screen/大屏背景.jpg");
  overflow: hidden;
  display: flex;
  font-size: 14px;

  .content {
    height: 65%;

    .ivu-col {
      height: 100%;
    }

    .circlePie {
      height: 100%;
      padding: 0 0 40px;
      text-align: center;
      position: relative;

      canvas {
        position: absolute;
        left: 50%;
        top: 0;
        transform: translate(-50%, 0);
      }

      #dot {
        background: rgba(0, 0, 0, 0);
      }
    }

    .list1 {
      background: url("~@/assets/images/screen/访客活动状态.png") no-repeat !important;
      background-size: auto 93% !important;
    }

    .list2 {
      background: url("~@/assets/images/screen/紫外消杀状态.png") no-repeat !important;
      background-size: auto 93% !important;
    }

    .list3 {
      background: url("~@/assets/images/screen/设备工作参数.png") no-repeat !important;
      background-size: auto 93% !important;
    }

    .list {
      height: 50%;
      background: url("~@/assets/images/screen/1111.png") no-repeat;
      background-size: auto 93%;
      position: relative;
      padding-top: 3%;

      .left,
      .right {
        /* background: #0d1341; */
      }

      .left,
      .right,
      .center {
        width: 100%;
        height: 90%;
        /* border: 1px solid #0d2451; */
        position: relative;

        #left1,
        #left2,
        #left3,
        #right1,
        #right2,
        #right3,
        #center2 {
          height: 100%;
        }

        .chart-68 {
          width: 68%;
          height: 100%;
          float: left;
        }

        .chart-100 {
          width: 100%;
          height: 100%;
          float: left;
          padding-top: 7%;
        }

        .chart-32 {
          width: 32%;
          height: 100%;
          float: left;
        }
      }
    }
  }

  .bottom-list {
    height: 35%;

    .ivu-col {
      height: 100%;

      .list {
        height: 100%;
        width: 33.3333%;
        padding-right: 1.5%;
        float: left;

        #bottom_4 {
          padding: 0 20px;
        }

        .bottom {
          width: 100%;
          height: 100%;
          /* border: 1px solid #0d2451; */
          position: relative;
        }
      }

      .right-bottom {
        width: 100%;
        padding-right: 0;

        .bottom1 {
          width: 100%;
        }
      }
    }
  }
}

.btmcenter {
  width: 100%;
  height: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
}

.iframe1 {
  display: flex;
  justify-content: center;
  padding-top: 3%;
  box-sizing: border-box;
}

.device {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;

  .top {
    display: flex;
    width: 100%;
    font-size: 1.7em;
    height: 50%;
    color: #fff;
    justify-content: center;
    align-items: center;

    .zt {
      display: block;
      width: 0.9em;
      height: 0.9em;
      background: green;
      border-radius: 50%;
    }

    .zt1 {
      display: block;
      width: 0.9em;
      height: 0.9em;
      background: red;
      border-radius: 50%;
    }
  }
}

.span50 {
  width: 50%;
  height: 30%;
  display: flex;
  /* justify-content: center; */
  align-items: center;
  padding-left: 3%;
  box-sizing: border-box;
}

.span100 {
  width: 100%;
  height: 30%;
  display: flex;
  /* justify-content: center; */
  align-items: center;
  padding-left: 5%;
  box-sizing: border-box;
}

#video5 {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 100%;
  height: 100%;
}

.title-8 {
  font-size: 18px;
  line-height: 25px;
  position: relative;
  top: 30%;
}

/* .angle1,.angle2,.angle3,.angle4{
  display: none;
} */
.imgcontainer {
  width: 100%;
  height: 95px;
  display: flex;
  justify-content: center;
}

.red {
  color: red;
  font-weight: 700;
}

.left1 {
  width: 33%;
  height: 100%;
}

.center1 {
  width: 32%;
  height: 100%;
  margin-left: 1%;
  display: flex;
  justify-content: center;
  align-items: center;
}

.right1 {
  width: 33%;
  height: 100%;
  margin-left: 1%;
}

.snhjzs {
  width: 100%;
  height: 32%;
  background: url("~@/assets/images/screen/common1.png") no-repeat;
  background-size: 100% 100%;
  margin-top: 3%;
}

.rt1 {
  width: 100%;
  height: 26%;
  background: url("~@/assets/images/screen/common1.png") no-repeat;
  background-size: 100% 100%;
  margin-top: 3%;
}

.rt2 {
  width: 100%;
  height: 25%;
  background: url("~@/assets/images/screen/common1.png") no-repeat;
  background-size: 100% 100%;
  margin-top: 3%;
}

.rt3 {
  width: 100%;
  height: 25%;
  background: url("~@/assets/images/screen/common1.png") no-repeat;
  background-size: 100% 100%;
  margin-top: 3%;
}

.ryhdzt {
  width: 100%;
  height: 18%;
  background: url("~@/assets/images/screen/common1.png") no-repeat;
  background-size: 100% 100%;
}

.jksp {
  width: 100%;
  height: 46%;
  background: url("~@/assets/images/screen/common1.png") no-repeat;
  background-size: 100% 100%;
  margin-top: 3%;
}

.titled {
  position: relative;
  width: 100%;
  height: 100%;
}

.aaa {
  height: 40%;
  width: 100%;
}

.chart-100 {
  width: 100%;
  height: 100%;
}

.left {
  width: 100%;
  height: 65%;
  margin-top: -1.5%;
}
.header {
  height: 193px;
  width: 100%;
  top:0;
  background: url("~@/assets/images/screen/大屏标题.png");
  background-size: 100% 100%;
  /* display: flex; */
  /* justify-content: center;
    align-items: center; */
  position: absolute;
  &-title {
    color: #75deef;
    font-size: 30px;
    letter-spacing: 10px;
  }
  .leftrange {
    height: 100%;
    position: absolute;
    left: 1%;
    top: 3%;
    color: #75deef;
    font-size: 28px;
  }
  .selectRange {
    height: 100%;
    position: absolute;
    right: 0;
    top: 5%;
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
#left_3 {
  width: 100%;
  height: 100%;
}
@media screen and (min-width: 2500px) {
  .page2 {
    zoom: 1.3;
  }
}
</style>

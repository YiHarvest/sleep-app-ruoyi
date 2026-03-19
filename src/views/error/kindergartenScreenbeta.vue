<template>
  <v-scale-screen :fullScreen="true">
    <section class="screen">
      <div class="head">
        <div style="font-size: 53px;width:550px;display: flex;
                  justify-content: space-around;
                  align-items: center;
                  margin-left:88px;letter-spacing: 73px;">国科健康</div>
        <div style="margin-top: 10px;width:550px;margin-left:22px;display: flex;
          justify-content: space-around;
          align-items: center;
      ">物联网环境监控平台(内测版)</div>
      </div>
      <div style="position: absolute; right: 0; top: 45px">
        <iframe
          scrolling="no"
          src="https://widget.tianqiapi.com/?style=tx&skin=banana&fontsize=24&color=fff&city=温州"
          frameborder="0"
          width="500"
          height="100"
          allowtransparency="true"
        ></iframe>
      </div>
      <div style="position: absolute; right: 308px; top: 64px;color:#fff;font-size:14px;font-weight:500;font-family: Verdana, '微软雅黑', '宋体';">
        <clock></clock>
      </div>
      <div style="position: absolute; left: 50px; top: 40px">
        <img
          src="~@/assets/kindergartenScreen/daochu1.png"
          style="width: 141px; height: auto; cursor: pointer"
          @click="openExport"
        />
      </div>
      <div class="center">
        <div class="leftbox">
          <div class="headbox">
            <div class="titlebox">紫外线照射剂量</div>
          </div>
          <div style="display: flex; width: 100%; height: 92%">
            <div
              style="
                width: 33%;
                height: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
              "
            >
              <div
                style="
                  width: 70%;
                  height: 84%;
                  border: 1.5px dashed #3bbee9;
                  margin-top: -12px;
                  border-radius: 6px;
                "
              >
                <div style="width: 100%; height: 65%; position: relative">
                  <charts ref="charts1"></charts>
                  <div
                    style="
                      position: absolute;
                      bottom: 30px;
                      color: #fff;
                      font-size: 20px;
                      left: 32px;
                    "
                  >
                    mJ/cm²
                  </div>
                  <div
                    style="
                      position: absolute;
                      bottom: 0;
                      width: 80%;
                      left: 10%;
                      border: 1px dashed #3bbee9;
                    "
                  ></div>
                </div>
                <div
                  style="
                    width: 100%;
                    height: 35%;
                    display: flex;
                    justify-content: center;
                    flex-direction: column;
                    align-items: center;
                    color: #fff;
                    font-size: 23px;
                  "
                >
                  <div style="font-weight: 700; font-size: 25px">
                    {{ devicearr.num2 }}%
                  </div>
                  <div style="margin-top: 4px">已完成</div>
                </div>
              </div>
            </div>
            <div
              style="
                width: 33%;
                height: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
              "
            >
              <div
                style="
                  width: 70%;
                  height: 84%;
                  border: 1.5px dashed #3bbee9;
                  margin-top: -12px;
                  border-radius: 6px;
                "
              >
                <div style="width: 100%; height: 65%; position: relative">
                  <charts ref="charts"></charts>
                  <div
                    style="
                      position: absolute;
                      bottom: 30px;
                      color: #fff;
                      font-size: 20px;
                      left: 32px;
                    "
                  >
                    mJ/cm²
                  </div>
                  <div
                    style="
                      position: absolute;
                      bottom: 0px;
                      width: 80%;
                      left: 10%;
                      border: 1px dashed #3bbee9;
                    "
                  ></div>
                </div>
                <div
                  style="
                    width: 100%;
                    height: 35%;
                    display: flex;
                    justify-content: center;
                    flex-direction: column;
                    align-items: center;
                    color: #fff;
                    font-size: 23px;
                  "
                >
                  <div style="font-weight: 700; font-size: 25px">
                    {{ devicearr.num3 }}%
                  </div>
                  <div style="margin-top: 4px">待完成</div>
                </div>
              </div>
            </div>
       
            <div
              style="
                width: 33%;
                height: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
              "
            >
              <div
                style="
                  width: 70%;
                  height: 84%;
                  border: 1.5px dashed #3bbee9;
                  margin-top: -12px;
                  border-radius: 6px;
                "
              >
                <div style="width: 100%; height: 65%; position: relative">
                  <charts ref="charts2"></charts>
                  <div
                    style="
                      position: absolute;
                      bottom: 30px;
                      color: #fff;
                      font-size: 20px;
                      left: 32px;
                    "
                  >
                    mJ/cm²
                  </div>
                  <div
                    style="
                      position: absolute;
                      bottom: 0;
                      width: 80%;
                      left: 10%;
                      border: 1px dashed #3bbee9;
                    "
                  ></div>
                </div>
                <div
                  style="
                    width: 100%;
                    height: 35%;
                    display: flex;
                    justify-content: center;
                    flex-direction: column;
                    align-items: center;
                    color: #fff;
                    font-size: 23px;
                  "
                >
                  <div style="font-weight: 700; font-size: 25px">
                    {{ devicearr.num1 }}%
                  </div>
                  <div style="margin-top: 4px">超过剂量</div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="leftbox1">
          <div class="headbox">
            <div class="titlebox">设备运行情况</div>
          </div>
          <div
            style="
              width: 100%;
              height: 60%;
              border-bottom: 1px solid #38b7e4;
              display: flex;
              flex-wrap: wrap;
              overflow-y: hidden;
              padding-bottom: 20px;
            "
          >
            <div
              @click="changeCurrentclass(index)"
              :class="{ currentclass: currentIndex == index }"
              style="
                width: 28.7%;
                height: 40px;
                border-radius: 4px;
                background: #2279b5;
                margin: 10px 0 0 20px;
                cursor: pointer;
                color: #fff;
                display: flex;
                justify-content: center;
                font-size: 23px;
                align-items: center;
              "
              v-for="(item, index) in classList"
              :key="index"
            >
              {{ item.name }}
            </div>
          </div>
          <div
            style="
              width: 100%;
              height: 33%;
              display: flex;
              flex-wrap: wrap;
              padding-top: 10px;
              padding-left: 40px;
            "
          >
            <div
              style="
                width: 50%;
                height: 25%;
                color: #fff;
                font-size: 23px;
                display: flex;
              "
              v-for="(item, index) in currentDeviceArr"
            >
              <div v-if="item.status[0].value && item.online">
                <img
                  src="~@/assets/kindergartenScreen/on1.png"
                  style="width: 27px; height: auto"
                />
              </div>
              <div v-else-if="!item.online">
                <img
                  src="~@/assets/kindergartenScreen/off1.png"
                  style="width: 27px; height: auto"
                />
              </div>
              <div v-else>
                <img
                  src="~@/assets/kindergartenScreen/off1.png"
                  style="width: 27px; height: auto"
                />
              </div>
              <div style="margin: 0 5px">{{ item.deviceName }}:</div>
              <div v-if="!item.online">离线</div>
              <div v-else-if="item.status[0].value">开机</div>
              <div v-else>关机</div>
            </div>
          </div>
        </div>
        <div class="rightbox" style="position: relative;">
          <div class="headbox">
            <div class="titlebox">紫外线消杀时长</div>
          </div>
          <div
            style="font-size: 20px; color: #fff; padding: 24px 55px 18px 55px;position: absolute;bottom:0px;right:0px;"
          >
            设定消毒时间:330分钟
          </div>
          <div
            style="font-size: 20px; color: #fff; padding: 24px 55px 20px 55px"
          >
          </div>
          <div
            style="
              width: 100%;
              height: 37px;
              display: flex;
              justify-content: center;
              align-items: center;
            "
          >
            <div
              style="
                width: 80%;
                height: 100%;
                background: #50668d;
                position: relative;
              "
            >
              <div
                style="
                  position: absolute;
                  left: 0;
                  top: 0;
                  color: #fff;
                  height: 100%;
                  background: #5accf2;
                  line-height: 40px;
                "
                v-if="percentage.time < 330"
                :style="{ width: (( percentage.time) / 330) * 100 + '%' }"
              >
                <div
                  style="
                    font-size: 20px;
                    white-space: nowrap;
                    padding-left:10px;
                  "
                >
                  {{  percentage.time }}分钟
                </div>
              </div>
              <div
                style="
                  position: absolute;
                  left: 0;
                  top: 0;
                  color: #fff;
                  height: 100%;
                  background: #5accf2;
                  line-height: 40px;
                  width:100%
                "
                v-else
               
              >
                <div
                  style="
                    position: absolute;
                    right: 0;
                    top: -35px;
                    font-size: 20px;
                  "
                >
                  330 分钟
                </div>
              </div>
            </div>
            <div
              style="
                position: absolute;
                right: 70px;
                font-size: 20px;
                color: #fff;
              "
            >
              {{330 -  percentage.time}}分钟
            </div>
            <div style="position: absolute;bottom:100px;left:57px;display: flex;justify-content: center;align-items: center;color:#fff">
              <div style="width:35px;height:25px;background: #5ACCF2;"></div>
              <div style="margin-left:10px">已消毒时长</div>
            </div>
            <div style="position: absolute;bottom:60px;left:57px;display: flex;justify-content: center;align-items: center;color:#fff">
              <div style="width:35px;height:25px;background: #50668D;"></div>
              <div style="margin-left:10px">未消毒时长</div>
            </div>
          </div>
        </div>
      </div>
      <div class="bottom">
        <div class="btleft" v-if="showco2">
          <div class="tj1">
            <div class="headbox">
              <div class="titlebox">室内光线</div>
            </div>
            <div class="chartbox">
              <co2Chart ref="co2Chart"></co2Chart>
            </div>
          </div>
          <div class="tj2">
            <div class="headbox">
              <div class="titlebox">室内噪音</div>
            </div>
            <div class="chartbox">
              <tvocChart ref="tvocChart"></tvocChart>
            </div>
          </div>
        </div>
        <div class="btleft" v-else>
          <div class="headbox">
            <div class="titlebox">视频监控</div>
          </div>
          <div class="co2tvoc">
            <div
              id="videocontainer5"
              style="
                width: 100%;
                height: 100%;
                margin-left: 7px;
                margin-top: -3px;
              "
            >
              <div id="video-container5"></div>
            </div>
          </div>
        </div>
        <div class="bcenter">
          <div class="wd">
            <div class="headbox">
              <div class="titlebox">室内相对病菌残留率</div>
            </div>

            <div
              style="
                position: relative;
                display: flex;
                align-items: center;
                width: 100%;
                margin-top: 30px;
                padding-left: 50px;
              "
            >
              <div
                style="
                  width: 200px;
                  height: 480px;
                  display: flex;
                  justify-content: center;
                  align-items: center;
                "
                v-if="currentdata.showNum"
              >
                <div
                  class="circlebox"
                  :class="{ circleboxErr: currentdata.currentNum > 20 }"
                >
                  <div v-if="currentdata.currentNum!='-.--'">{{ currentdata.currentNum }}%</div>
                  <div v-else style="font-size:58px;">{{ currentdata.currentNum }}</div>
                </div>
              </div>
              <div
                style="
                  width: 200px;
                  height: 480px;
                  display: flex;
                  justify-content: center;
                  align-items: center;
                "
                v-else
              >
                <div
                  class="circlebox"
                  :class="{ circleboxErr: currentdata.showErr }"
                >
                  <countTo
                    :startVal="startVal"
                    :endVal="endVal"
                    :duration="duration"
                    :decimals="2"
                    suffix="%"
                    ref="countTo"
                  ></countTo>
                </div>
              </div>
              <div style="width: 100px; height: 200px; position: relative">
                <img
                  src="~@/assets/device/line5.png"
                  style="
                    width: 300px;
                    height: 280px;
                    position: relative;
                    left: -31px;
                    top: -27px;
                  "
                />
                <!-- 11111111111111111111 -->
                <div
                  style="
                    width: 204px;
                    height: 80px;
                    background: rgba(255, 255, 255, 0.25);
                    position: absolute;
                    top: -69px;
                    left: 65px;
                    border-radius: 7px;
                    position: absolute;
                  "
                >
                  <div
                    style="
                      width: 100%;
                      height: 45%;
                      display: flex;
                      justify-content: center;
                      align-items: center;
                      color: #fff;
                      font-size: 22px;
                    "
                  >
                    本次消毒时长
                  </div>
                  <div
                    style="
                      width: 100%;
                      height: 50%;
                      display: flex;
                      justify-content: center;
                      align-items: center;
                      color: #fff;
                      font-size: 22px;
                    "
                  >
                    <timer :seconds1="seconds2" :isStop="isStop" :is30 = true></timer>
                  </div>
                </div>
                <!-- 22222222222222222222222222 -->
                <div
                  style="
                    width: 204px;
                    height: 80px;
                    background: rgba(255, 255, 255, 0.25);
                    position: absolute;

                    top: 172px;
                    left: 65px;
                    border-radius: 7px;
                    position: absolute;
                  "
                >
                  <div
                    style="
                      width: 100%;
                      height: 45%;
                      display: flex;
                      justify-content: center;
                      align-items: center;
                      color: #fff;
                      font-size: 22px;
                    "
                  >
                    今日消毒总时长
                  </div>
                  <div
                    style="
                      width: 100%;
                      height: 50%;
                      display: flex;
                      justify-content: center;
                      align-items: center;
                      color: #fff;
                      font-size: 22px;
                    "
                  >
                    <timer :seconds1="seconds1" :isStop="isStop"></timer>
                  </div>
                </div>
                <!-- 333333333333333333333333333 -->
                <div
                  style="
                    width: 204px;
                    height: 80px;
                    background: rgba(255, 255, 255, 0.25);
                    position: absolute;
                    top: 52px;
                    left: 65px;
                    border-radius: 7px;
                    position: absolute;
                  "
                >
                  <div
                    style="
                      width: 100%;
                      height: 45%;
                      display: flex;
                      justify-content: center;
                      align-items: center;
                      color: #fff;
                      font-size: 22px;
                    "
                  >
                  今日已消毒
                  </div>
                  <div
                    style="
                      width: 100%;
                      height: 50%;
                      display: flex;
                      justify-content: center;
                      align-items: center;
                      color: #fff;
                      font-size: 33px;
                    "
                  >
                    <span style="font-size:40px;margin-right: 3px"
                      >{{ Math.floor(this.percentage.currentTime1 / 30) }}
                    </span>
                    次
                  </div>
                </div>
              </div>
              <div
                style="
                  color: #fff;
                  font-size: 22px;
                  position: absolute;
                  bottom: 0px;
                  right: 20px;
                "
              >
                <!-- *30分钟为1个消毒频次，杀菌率可达99.9%。 -->
              </div>
            </div>
          </div>
        </div>
        <div class="bright">
          <div class="tj1">
            <div class="headbox">
              <div class="titlebox">室内温湿度</div>
            </div>
            <div class="chartbox">
              <wdChart ref="wdChart"></wdChart>
            </div>
          </div>
          <div class="tj2">
            <div class="headbox">
              <div class="titlebox">室内二氧化碳浓度</div>
            </div>
            <div class="chartbox">
              <sdChart ref="sdChart"></sdChart>
            </div>
          </div>
        </div>
      </div>
      <el-dialog
        title="消毒数据列表"
        :visible.sync="dialogVisible"
        width="70%"
        :center="true"
        :append-to-body="true"
      >
        <div style="width: 100%; min-height: 500px">
          <div
            style="
              width: 100%;
              height: 120px;
              margin-top: 20px;
              position: relative;
              background: #fff;
              border-radius: 4px;
              padding: 0 40px;
              display: flex;
              align-items: center;
            "
            v-for="(item, index) in tableData"
            :key="index"
          >
            <img src="~@/assets/device/pdf.png" />
            <div style="color: #000; margin: 0 20px">
              <div style="font-size: 24px; font-weight: 600">
                {{ item.fileName }}
              </div>
              <div style="margin-top: 5px; font-size: 20px">
                {{ item.createTime.replace("T", "  ") }}
              </div>
            </div>
            <div
              style="position: absolute; right: 40px; cursor: pointer"
              @click="downLoad(item)"
            >
              <img
                src="~@/assets/device/download.png"
                style="position: relative; top: 4px"
              />
              <span
                style="
                  font-size: 20px;
                  color: #21c3ff;
                  margin-left: 30px;
                  font-weight: 700;
                "
                >下 载</span
              >
            </div>
          </div>
          <div
            style="
              width: 100%;
              height: 100px;
              display: flex;
              justify-content: center;
              align-items: center;
            "
          >
            <el-pagination
              background
              layout="prev, pager, next"
              @current-change="handleCurrentChange"
              :current-page="page.pageNo"
              :total="page.total"
              :page-size="page.pageSize"
            >
            </el-pagination>
          </div>
        </div>
        <div style="position: relative; width: 100%; height: 40px">
          <el-button
            @click="dialogVisible = false"
            style="position: absolute; right: 20px"
            >取 消</el-button
          >
        </div>
      </el-dialog>
    </section>
  </v-scale-screen>
</template>

<script>
import barChart from "./echarts/barChart";
import xsChart from "./echarts/xsChart";
import sdChart from "./echarts/sdChart";
import wdChart from "./echarts/wdChart";
import co2Chart from "./echarts/co2Chart";
import tvocChart from "./echarts/tvocChart";
import ziwaiChart from "./echarts/ziwaiChart";
import countTo from "vue-count-to";
import timer from "./timer.vue";
import charts from "./echarts/charts1.vue";
import clock from './clock.vue'
import {
  durationStatistics,
  getSevenStatistics,
  ScreenList,
  getDtitDeviceInfo,
  deviceStatusList,
  screenFileList,
  getDeviceRunTimeData,
} from "@/api/login";
import "../home/home/ezuikit.js";
export default {
  data() {
    return {
      showco2: true,
      videotoken: "",
      player5: null,
      dialogVisible: false,
      deviceList: {
        tvoc: 0,
        temp: 0,
        co2: 0,
        pm10: 0,
        pm01: 0,
        ch2o: 0,
        lux: 0,
        pm25: 0,
        humidity: 0,
        db: 0,
      },
      startVal: 100,
      endVal: 0,
      currentclassName: "",
      currentIndex: 0,
      currentClass: {},
      currentHjdevice: "",
      uvcdevice: "",
      uvcIndex: 0,
      uvcList: [],
      timer1: null,
      intervalId: null,
      timer2: null,
      Devicearr: [],
      currentDeviceArr: [],
      classList: [],
      showLixian: false,
      percentage: {
        time: 0,
        jiliang: 0,
        currentTime: 0,
        currentJL: 0,
        jiliang2: 0,
        leftTime: 0,
        online: false,
        currentTime1: 0,
      },
      page: {
        pageNo: 1,
        pageSize: 3,
        total: 0,
        parentId: 2,
      },
      tableData: [],
      devicearr: {
        num1: 0,
        num2: 0,
        num3: 0,
      },
      currentdata: {
        showErr: true,
        showNum: false,
        currentNum: 0,
      },
      duration: 1000,
      seconds1: 0,
      isStop: false,
      seconds2: 0,
    };
  },
  components: {
    barChart,
    xsChart,
    sdChart,
    wdChart,
    co2Chart,
    tvocChart,
    ziwaiChart,
    countTo,
    timer,
    charts,
    clock
  },
  mounted() {
    if (window.player5) {
      window.player5 = null;
    }
    // this.getScreenList();
    this.classList = [{ name: "109展厅" }];
    this.intervalId = setInterval(() => {
      // 刷新页面的逻辑，例如重新加载数据
      this.refreshPage();
    }, 1000 * 60 * 60 * 2); //

    this.getSeven();
    this.getinfo();
    this.getDeviceList();
    var _this = this;
    this.getCenterList();
    this.timer1 = setInterval(() => {
      _this.getSeven();
      _this.getinfo();
      _this.getDeviceList();
      _this.getCenterList();
    }, 30000);
  },
  beforeDestroy() {
    if (window.player5) {
      window.player5.stop();
      window.player5 = null;
    }
    if (this.intervalId) {
      clearInterval(this.intervalId);
    }
    if (this.timer1) {
      clearInterval(this.timer1);
    }
  },
  destoryed() {},
  methods: {
    refreshPage() {
      window.location.reload();
    },
    getCenterList() {
      getDeviceRunTimeData("9ba45c24cd90e9ac").then((res) => {
        let msg = res.data[0];
        this.percentage.currentTime1 = msg.deviceRunTime / 60;
        this.seconds1 = msg.deviceRunTime;
        if (!msg.deviceLastSwitch) {
          // 设备关闭
          this.isStop = true;
        } else {
          // 设备开启
          this.isStop = false;
        }
        if (msg.deviceLastSwitchTime == 0) {
          this.seconds2 = 0;
        } else {
          if (!msg.deviceLastSwitch) {
          // 设备关闭
            let aaa = sessionStorage.getItem('timestamp')
            if(aaa){
              this.seconds2 = +aaa
            }
          } else {
            // 设备开启
            let currentTime = Date.now();
            let timestamp = currentTime - msg.deviceLastSwitchTime;
            
            this.seconds2 = Math.floor(timestamp / 1000);
            sessionStorage.setItem('timestamp',this.seconds2)

             
          }

        }
        let min = Math.floor(this.seconds2/60)
        let min1 =  min - Math.floor(min / 30) * 30
        console.log(min1)
        this.startVal = ((30-min1) / 30) * 100
        
        this.duration = (30-min1) * 60000 * 6.3
      });
    },
    getinfo() {
      var _this = this;
      // durationStatistics(this.aa[this.uvcIndex]).then((res) => {
      durationStatistics("9ba45c24cd90e9ac").then((res) => {
        let obj = res.data;
        const keys = Object.keys(obj);
        const lastKey = keys[keys.length - 1];
        const lastValue = obj[lastKey];
        let value = +lastValue.morningCount + +lastValue.afternoonCount;
        _this.percentage.time = value;
        _this.percentage.jiliang = +(
          (((720 / 30) * value) / 6600) *
          100
        ).toFixed(1);
        _this.percentage.currentJL = (_this.percentage.jiliang * 66).toFixed(0);
        _this.percentage.currentTime = +value;
        _this.percentage.leftTime = 330 - _this.percentage.currentTime;
        if (+_this.percentage.jiliang > 100) {
          _this.percentage.jiliang2 = +_this.percentage.jiliang - 100;
          _this.devicearr.num1 = _this.percentage.jiliang2.toFixed(1);
          _this.devicearr.num2 = 100;
          _this.devicearr.num3 = 0;
        } else {
          _this.devicearr.num1 = 0;
          _this.devicearr.num2 = _this.percentage.jiliang.toFixed(1);
          _this.devicearr.num3 = (100 - _this.percentage.jiliang).toFixed(1);
        }
        this.$refs.charts.setChart((_this.devicearr.num3 / 100).toFixed(2));
        this.$refs.charts1.setChart((_this.devicearr.num2 / 100).toFixed(2));
        this.$refs.charts2.setChart((_this.devicearr.num1 / 100).toFixed(2));
      });
    },
    openExport() {
      let params = {
        ...this.page,
      };
      this.dialogVisible = true;
      screenFileList(params).then((res) => {
        this.page.total = res.data.total;
        this.tableData = res.data.records;
        // console.log(res.data.records)
      });
    },
    handleCurrentChange(item) {
      this.page.pageNo = item;
      this.openExport();
    },
    downLoad(item) {
      window.open(item.fileUrl);
    },
    getcurrentStatus() {
      if (!this.percentage.online) {
        this.currentdata.showNum = true;
        if (this.percentage.currentTime1 < 30) {
          this.currentdata.currentNum = (
            100 -
            this.percentage.currentTime1 / 30
          ).toFixed(1);
        } else {
          this.currentdata.currentNum = '-.--';
        }
      } else {
        this.currentdata.showNum = false;
      }
      let currentsz =
        this.percentage.currentTime1 -
        Math.floor(this.percentage.currentTime1 / 30) * 30;

      let num = (currentsz / 30) * 100;

      // this.startVal = +(100 - num.toFixed(1));

      // this.duration = +(30 - currentsz) * 60000 * 6.7;

      // if (this.startVal > 20) {
      //   this.currentdata.showErr = true;
      // } else {
      //   this.currentdata.showErr = false;
      // }
    },
    getSeven() {
      var _this = this;
      getSevenStatistics("dtit-640-9").then((res) => {
        _this.$refs.wdChart.setChart(
          res.data.temperatureList,
          res.data.humidityList
        );
        _this.$refs.tvocChart.setChart(res.data.dbList);
        _this.$refs.co2Chart.setChart(res.data.luxList);
        _this.$refs.sdChart.setChart(res.data.co2List);
      });
    },
    getScreenList() {
      ScreenList("2").then((res) => {
        this.classList = res.data;
        this.playClass();
        this.interPlay();
        this.initUvc();
        setInterval(() => {
          if (this.currentIndex == this.classList.length - 1) {
            this.currentIndex = 0;
          } else {
            this.currentIndex++;
          }
          this.interPlay();
          this.initUvc();
          this.getDeviceList(this.currentIndex);
        }, 120000);
      });
    },
    playClass() {
      this.currentclassName = this.classList[0].name;
      this.currentClass = JSON.parse(this.classList[0].devicesDetail);
      this.uvcList = this.currentClass.uvLight;
      this.uvcdevice = this.uvcList[0];
      this.uvcIndex = 0;
      this.currentHjdevice = this.currentClass.environment;
      //获取环境参数
      this.getDevice();
      this.getSeven();
      //获取紫外设备
      this.getinfo();
      this.getDeviceList(0);
    },
    changeCurrentclass(i) {
      this.currentIndex = i;
      this.interPlay();
      this.initUvc();
      this.getDeviceList(i);
    },
    initUvc() {
      clearInterval(this.timer2);
      this.timer2 = null;
      this.uvcdevice = this.uvcList[this.uvcIndex];
      this.getinfo();
    },
    getDeviceList(index) {
      deviceStatusList("9ba45c24cd90e9ac").then((res) => {
        this.currentDeviceArr = res.data;
        this.percentage.online = this.currentDeviceArr[0].status[0].value;
        setTimeout(() => {
          this.getcurrentStatus();
        }, 100);
      });
    },
    getCurrentDevice() {},
    interPlay() {
      clearInterval(this.timer1);
      this.timer1 = null;
      this.currentclassName = this.classList[this.currentIndex].name;
      this.currentClass = JSON.parse(
        this.classList[this.currentIndex].devicesDetail
      );
      this.uvcList = this.currentClass.uvLight;
      this.currentHjdevice = this.currentClass.environment;
      //获取环境参数
      this.timer1 = setInterval(() => {
        this.getDevice();
        this.getSeven();
      }, 60000);
      this.getDevice();
      this.getSeven();
    },
    format() {
      return this.percentage.currentTime + "分钟";
    },

    format1() {
      return this.percentage.currentJL + "mJ/cm²";
    },
    getDevice() {
      // 获取环境参数
      // this.$http
      //   .get(
      //     "https://service.datatellit.com/open/lte/sensor?extzoneid=639&seq=1")
      //   .then((res) => {
      //     this.deviceList = res.data.data
      //   });
      getDtitDeviceInfo("dtit-640-9").then((res) => {
        let flag = this.timeDifference(res.data.data.createdAtFormat);
        if (flag) {
          this.deviceList = res.data.data;
          this.showLixian = false;
        } else {
          this.showLixian = true;
        }
      });
    },
    timeDifference(startTime) {
      var startDate = new Date(startTime);
      var endTime = new Date();
      // 计算两个时间点之间的毫秒差
      var timeDifferenceInMilliseconds =
        endTime.getTime() - startDate.getTime();
      // 将毫秒差转换为分钟
      var minutesDifference = Math.round(timeDifferenceInMilliseconds / 60000);
      if (minutesDifference > 30) {
        return false;
      } else {
        return true;
      }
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
          this.videoplay();
        });
    },
    videoplay() {
      var div = document.getElementById("videocontainer5");
      var w = div.offsetWidth - 10; // 返回元素的总宽度
      var h = div.offsetHeight; // 返回元素的总高度
      let jumpTitle = "L22991174";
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
  },
};
</script>
<style>
* {
  font-family: "等线" !important;
}
.el-progress__text {
  color: #fff !important;
  font-size: 38px !important;
}
.el-dialog__title {
  font-weight: 700 !important;
  font-size: 26px;
}
.el-dialog__header {
  background: #f0f0f0;
  border-bottom: 1px solid rgba(0, 0, 0, 0.2);
  height: 60px;
}
.el-dialog__body {
  background: #f0f0f0;
}
.el-progress__text {
  font-size: 24px !important;
  font-weight: 700;
}
.custom-progress .el-progress__text {
  font-size: 44px !important;
}
</style>
<style lang="scss" scoped>
.circlebox {
  width: 220px;
  height: 220px;
  display: flex;
  justify-content: center;
  align-items: center;
  background: url("~@/assets/kindergartenScreen/circle11.png") no-repeat;
  background-size: 100% 100%;
  font-size: 45px;
  color: #000;
  position: relative;
  z-index: 99;
}
.circleboxErr {
  width: 200px;
  height: 200px;
  display: flex;
  justify-content: center;
  align-items: center;
  background: url("~@/assets/kindergartenScreen/circle11.png") no-repeat;
  // background: url("~@/assets/kindergartenScreen/circle2.png") no-repeat;
  background-size: 100% 100%;
  font-size: 45px;
  color: #000;
  position: relative;
  z-index: 99;
}
.screen {
  width: 100%;
  height: 100%;
  position: relative;
  background: url("~@/assets/kindergartenScreen/kindergartenBackground.png")
    no-repeat;
  .head {
    width: 100%;
    height: 165px;
    background: url("~@/assets/kindergartenScreen/head1.png") no-repeat;
    color: #fff;
    display: flex;
    font-weight: 700;
    font-size: 34px;
    padding-top: 26px;
    flex-direction: column;
    align-items: center;
  }
  .center {
    width: 100%;
    height: 270px;
    padding: 0 50px;
    margin-top: 20px;
    display: flex;
    .leftbox {
      width: 568px;
      height: 270px;
      background: url("~@/assets/kindergartenScreen/kuang1.png") no-repeat;
      background-size: 100% 100%;
    }
    .leftbox1 {
      width: 568px;
      height: 270px;
      background: url("~@/assets/kindergartenScreen/kuang1.png") no-repeat;
      background-size: 100% 100%;
      margin-left: 62px;
    }
    .rightbox {
      width: 568px;
      height: 270px;
      background: url("~@/assets/kindergartenScreen/kuang1.png") no-repeat;
      margin-left: 50px;
      background-size: 100% 100%;
    }
  }
  .bottom {
    width: 100%;
    height: 555px;
    margin-top: 50px;
    padding: 0 50px;
    display: flex;
    .btleft {
      width: 600px;
      height: 555px;
      // background: url("~@/assets/kindergartenScreen/kuang2.png") no-repeat;
    }
    .bcenter {
      margin-left: 30px;
      width: 568px;
      height: 555px;
      position: relative;
      .wd {
        width: 568px;
        height: 531px;
        background: url("~@/assets/kindergartenScreen/kuang2.png") no-repeat;
        background-size: 100% 100%;
        position: relative;
      }
    }
    .bright {
      margin-left: 50px;
      width: 568px;
      height: 555px;
    }
    .tj1 {
      width: 568px;
      height: 250px;
      background: url("~@/assets/kindergartenScreen/kuang3.png") no-repeat;
      background-size: 100% 100%;
    }
    .tj2 {
      margin-top: 30px;
      width: 568px;
      height: 250px;
      background: url("~@/assets/kindergartenScreen/kuang3.png") no-repeat;
      background-size: 100% 100%;
    }
  }
}
.headbox {
  width: 100%;
  height: 20px;
  display: flex;
  justify-content: center;

  .titlebox {
    width: 208px;
    height: 30px;
    background: url("~@/assets/kindergartenScreen/title.png") no-repeat;
    background-size: 100% 100%;
    margin-top: -15px;
    color: #fff;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 20px;
  }
  .titlebox1 {
    width: 280px;
    height: 30px;
    background: url("~@/assets/kindergartenScreen/title2.png") no-repeat;
    background-size: 100% 100%;
    margin-top: -15px;
    color: #fff;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 20px;
  }
}
.chartbox {
  width: 100%;
  height: 235px;
}
.chartbox1 {
  width: 100%;
  height: 275px;
}
.hjcs {
  width: 100%;
  height: 235px;
  // position: relative;
  z-index: 999;
  .headhx {
    width: 100%;
    height: 140px;
    display: flex;
    padding-top: 5px;
  }
  .btmhx {
    width: 100%;
    height: 140px;
    margin-top: 20px;
    display: flex;
  }
  .hjbl {
    width: 163px;
    height: 130px;
    background: #5899ce;
    margin-left: 20px;
    border-radius: 10px;
    padding-top: 10px;
    display: flex;
    position: relative;
    .leftimg {
      width: 40px;
      height: 100px;
      display: flex;
      justify-content: center;
      align-items: center;
      margin-left: 5px;
      img {
        width: 35px;
        height: auto;
      }
    }
    .right {
      width: 90px;
      height: 100px;
      color: #fff;
      font-size: 20px;
      margin-left: 3px;
      .pm25 {
        width: 90px;
        height: 50px;
        padding-top: 20px;
      }
      .ugm3 {
        width: 90px;
        height: 50px;
      }
    }
  }
}
.co2tvoc {
  width: 565px;
  height: 565px;
  .co2 {
    width: 565px;
    height: 280px;
  }
  .tvoc {
    width: 565px;
    height: 280px;
    margin-top: 5px;
  }
}
.zt {
  display: block;
  width: 23px;
  height: 23px;
  background: green;
  border-radius: 50%;
  margin: 0 10px;
}

.zt1 {
  display: block;
  width: 23px;
  height: 23px;
  background: red;
  border-radius: 50%;
  margin: 0 10px;
}
.currentclass {
  background: #3bbee9;
  border: 2px solid #01fbf8;
}
</style>

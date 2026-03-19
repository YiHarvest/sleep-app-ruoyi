<template>
  <div class="container">
    <div class="lefttop">
      <!-- <div class="commontitle">
        <div
          style="color: #fff; font-size: 28px; font-weight: 600"
          v-if="!showTq"
          @click="showHis"
        >
          睡眠监测
        </div>

        <div
          style="color: #fff; font-size: 40px; font-weight: 600"
          v-if="showTq"
          @click="showHis"
        >
          睡眠监测
        </div>

      </div> -->
      <div style="width: 100%; height: 105%">
        <div style="width: 100%; height: 48%; margin-top: 1%; display: flex">
          <div class="smallbox0" @click="showHis">
            <div
              style="
                width: 100%;
                height: 100%;
                background: rgba(11, 48, 247, 0.4);
              "
              v-if="userinfo.rc"
            >
              <div class="headbox">
                <img src="~@/assets/bedroom/jcicon.png" alt="" />
                <div style="font-size: 1.8em; color: #fff; margin-left: 3%">
                  入床检测
                </div>
              </div>
              <div class="bottombox">
                <div
                  style="font-size: 3.5em"
                  class="boxText1"
                  v-if="userinfo.rc"
                >
                  入床
                </div>
                <div
                  style="font-size: 3em"
                  class="boxText1"
                  v-if="!userinfo.rc"
                >
                  离床
                </div>
              </div>
            </div>
            <div style="width: 100%; height: 100%" v-if="!userinfo.rc">
              <div class="headbox">
                <img src="~@/assets/bedroom/jcicon.png" alt="" />
                <div style="font-size: 1.8em; color: #fff; margin-left: 3%">
                  入床检测
                </div>
              </div>
              <div class="bottombox">
                <div style="font-size: 3.5em" class="boxText1">离床</div>
              </div>
            </div>
          </div>
          <div
            class="smallbox0 ml1"
            v-for="(item, index) in TableData"
            :key="index"
          >
            <div class="headbox" style="height: 47%">
              <img src="~@/assets/bedroom/hxlicon.png" v-if="item.type == 1" />
              <img src="~@/assets/bedroom/mb.png" v-if="item.type == 2" />
              <img src="~@/assets/bedroom/twicon.png" v-if="item.type == 3" />
              <img src="~@/assets/bedroom/xyicon.png" v-if="item.type == 4" />
              <img src="~@/assets/bedroom/xyaicon.png" v-if="item.type == 5" />
              <img src="~@/assets/bedroom/twicon.png" v-if="item.type == 6" />
              <div style="font-size: 1.8em; color: #fff; margin-left: 3%">
                {{ item.name }}
              </div>
            </div>
            <div class="bottombox" style="flex-direction: column">
              <div
                style="
                  width: 100%;
                  height: 100%;
                  display: flex;
                  justify-content: center;
                  align-items: center;
                "
              >
                <div style="font-size: 4em" class="boxText1">
                  {{ item.value }}
                </div>
                <div
                  class="boxText2"
                  style="
                    font-size: 1.7em;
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
          <div class="smallbox0" style="margin-left: 1%; width: 25%">
            <div
              style="
                width: 100%;
                height: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
              "
            >
              <div style="width: 15%; height: 100%">
                <div
                  class="headbox"
                  style="height: 47%; display: flex; justify-content: center"
                >
                  <img src="~@/assets/bedroom/xyaicon.png" alt="" />
                </div>
              </div>
              <div style="width: 65%; height: 100%">
                <div class="headbox" style="height: 47%">
                  <div
                    style="
                      font-size: 1.8em;
                      color: #fff;
                      margin-left: 3%;
                      display: flex;
                      justify-content: space-between;
                      width: 100%;
                    "
                  >
                    <div>舒张压</div>
                    <div>收缩压</div>
                  </div>
                </div>
                <div
                  class="bottombox"
                  style="flex-direction: column; margin-left: -20px"
                >
                  <div
                    style="
                      width: 100%;
                      height: 100%;
                      display: flex;
                      justify-content: space-around;
                      align-items: center;
                    "
                  >
                    <div style="font-size: 4em" class="boxText1">
                      {{ xueya1 }}
                    </div>
                    <div
                      style="font-size: 4em; margin-left: 6%"
                      class="boxText1"
                    >
                      {{ xueya2 }}
                    </div>
                  </div>
                </div>
              </div>
              <div style="width: 20%; height: 100%">
                <div class="headbox" style="height: 47%"></div>
                <div
                  class="bottombox"
                  style="flex-direction: column; height: 100%"
                >
                  <div
                    style="
                      width: 100%;
                      height: 100%;
                      display: flex;
                      justify-content: center;
                      align-items: center;
                    "
                  >
                    <div
                      class="boxText2"
                      style="
                        font-size: 1.8em;
                        margin-left: -20px;
                        margin-top: -96%;
                        font-family: 'yahei' !important;
                      "
                    >
                      mmHg
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div
          style="
            width: 100%;
            height: 35%;
            border-radius: 4px;
            margin-top: 1%;
            color: #fff;
            display: flex;
            align-items: center;
            font-size: 1.5em;
          "
        >
          <div
            style="
              width: 16%;
              height: 100%;
              background: rgba(85, 149, 213, 0.3);
              display: flex;
              justify-content: center;
              align-items: center;
              font-size: 1.5em;
              border-radius: 4px;
            "
          >
            历史数据:
          </div>
          <div
            style="
              width: 16%;
              height: 100%;
              background: rgba(85, 149, 213, 0.3);
              margin-left: 1%;
              justify-content: center;
              align-items: center;
              font-size: 1.6em;
              border-radius: 4px;
            "
          >
            <div
              style="
                width: 100%;
                height: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
              "
            >
              <div style="font-size: 1.7em" class="boxText1">
                {{ hisData.breathe }}
              </div>
              <div
                class="boxText2"
                style="
                  font-size: 0.7em;
                  margin-left: 3%;
                  margin-top: 2%;
                  font-family: 'yahei' !important;
                "
              >
                次/分
              </div>
            </div>
          </div>
          <div
            style="
              width: 16%;
              height: 100%;
              background: rgba(85, 149, 213, 0.3);
              margin-left: 1%;
              justify-content: center;
              align-items: center;
              font-size: 1.6em;
              border-radius: 4px;
            "
          >
            <div
              style="
                width: 100%;
                height: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
              "
            >
              <div style="font-size: 1.7em" class="boxText1">
                {{ hisData.Heart }}
              </div>
              <div
                class="boxText2"
                style="
                  font-size: 0.7em;
                  margin-left: 3%;
                  margin-top: 2%;
                  font-family: 'yahei' !important;
                "
              >
                次/分
              </div>
            </div>
          </div>
          <!-- <div
            style="
              width: 16%;
              height: 100%;
              background: rgba(0, 0, 0, 0.3);
              margin-left: 1%;
              justify-content: center;
              align-items: center;
              font-size: 1.6em;
              border-radius: 4px;
            "
          >
            <div
              style="
                width: 100%;
                height: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
              "
            >
              <div style="font-size: 1.3em" class="boxText1">
                {{ hisData.Heart2 }}
              </div>
              <div
                class="boxText2"
                style="
                  font-size: 0.7em;
                  margin-left: 3%;
                  margin-top: 2%;
                  font-family: 'yahei' !important;
                "
              >
                次/分
              </div>
            </div>
          </div> -->
          <!-- <div
            style="
              width: 16%;
              height: 100%;
              background: rgba(0, 0, 0, 0.3);
              margin-left: 1%;
              justify-content: center;
              align-items: center;
              font-size: 1.6em;
              border-radius: 4px;
            "
          >
            <div
              style="
                width: 100%;
                height: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
              "
            >
              <div style="font-size: 1.3em" class="boxText1">
                {{ heart3 }}
              </div>
              <div
                class="boxText2"
                style="
                  font-size: 0.7em;
                  margin-left: 3%;
                  margin-top: 2%;
                  font-family: 'yahei' !important;
                "
              >
                次/分
              </div>
            </div>
          </div> -->
          <div
            style="
              width: 16%;
              height: 100%;
              background: rgba(85, 149, 213, 0.3);
              margin-left: 1%;
              justify-content: center;
              align-items: center;
              font-size: 1.6em;
              border-radius: 4px;
            "
          >
            <div
              style="
                width: 100%;
                height: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
              "
            >
              <div style="font-size: 1.7em" class="boxText1">
                {{ hisData.Spo2 }}
              </div>
              <div
                class="boxText2"
                style="
                  font-size: 0.7em;
                  margin-left: 3%;
                  margin-top: 2%;
                  font-family: 'yahei' !important;
                "
              >
                %
              </div>
            </div>
          </div>
          <div
            style="
              width: 25%;
              height: 100%;
              background: rgba(85, 149, 213, 0.3);
              margin-left: 1%;
              justify-content: center;
              align-items: center;
              font-size: 1.6em;
              border-radius: 4px;
              display: flex;
            "
          >
            <div style="width: 15%; height: 100%">
              <div
                class="headbox"
                style="height: 47%; display: flex; justify-content: center"
              ></div>
            </div>
            <div style="width: 65%; height: 100%">
              <div
                class="bottombox"
                style="flex-direction: column; height: 100%"
              >
                <div
                  style="
                    width: 100%;
                    height: 100%;
                    display: flex;
                    justify-content: space-around;
                    align-items: center;
                    margin-left: -20px;
                  "
                >
                  <div style="font-size: 1.7em" class="boxText1">
                    {{ hisData.Dbp }}
                  </div>
                  <div
                    style="font-size: 1.7em; margin-left: 6%"
                    class="boxText1"
                  >
                    {{ hisData.Sys }}
                  </div>
                </div>
              </div>
            </div>
            <div style="width: 20%; height: 100%">
              <div class="headbox" style="height: 47%"></div>
              <div class="bottombox" style="flex-direction: column">
                <div
                  style="
                    width: 100%;
                    height: 100%;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                  "
                >
                  <div
                    class="boxText2"
                    style="
                      font-size: 0.8em;
                      margin-left: -20px;
                      margin-top: -26%;
                      font-family: 'yahei' !important;
                    "
                  >
                    mmHg
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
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
        </div>
        <div style="width: 100%; height: 20%; margin-top: 2%; display: flex">
          <div class="smallbox0">
            <div class="headbox">
              <img src="~@/assets/device/PM2.5.png" style="width: 20%" />
              <div style="font-size: 1.8em; color: #fff; margin-left: 3%">
                PM2.5
              </div>
            </div>
            <div class="bottombox">
              <div style="font-size: 3em" class="boxText1">
                {{ devicesInfo.pm25.value }}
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
        </div> -->
      </div>
    </div>
    <el-dialog
      title="历史睡眠数据"
      :visible.sync="dialogVisible"
      custom-class="no-header-dialog"
      width="60%"
    >
      <div style="width: 100%; height: 300px; color: #000">
        <div style="display: flex; font-size: 1.8em; align-items: center">
          <div style="position: relative; top: 3px">请选择日期查询:</div>
          <div style="margin-left: 20px">
            <el-date-picker
              v-model="value1"
              type="date"
              format="yyyy-MM-dd"
              value-format="yyyy-MM-dd"
              placeholder="选择日期"
            >
            </el-date-picker>
          </div>
          <div style="margin-left: 20px">
            <el-button @click="getRandomData">查询</el-button>
            <!-- <el-button @click="gethisData">查询</el-button> -->
          </div>
        </div>
        <div style="display: flex; position: relative; margin-top: 30px">
          <div>
            <div style="font-size: 1.6em; padding: 0 80px; display: flex">
              <div>夜起次数:</div>
              <div>{{ sleepData.awakenCount }} 次</div>
            </div>
            <div
              style="
                font-size: 1.6em;
                padding: 0 80px;
                display: flex;
                margin-top: 20px;
              "
            >
              <div>睡眠效率:</div>
              <div>{{ sleepData.sleepEff }} %</div>
              <div style="font-size:.8em;display:flex;align-items: center;">(有效睡眠时间占总睡眠时长的比重)</div>
            </div>
          
            <div
              style="
                font-size: 1.6em;
                padding: 0 80px;
                display: flex;
                margin-top: 20px;
              "
            >
              <div>入睡时间:</div>
              <div>{{ sleepData.asleepTime }}h</div>
              <div style="font-size:.8em;display:flex;align-items: center;">(表示从入床开始到进入睡眠的时长)</div>
            </div>
            <div
              style="
                font-size: 1.6em;
                padding: 0 80px;
                display: flex;
                margin-top: 20px;
              "
            >
              <div>睡眠质量:</div>
              <div>{{ sleepData.sleepQuality }}</div>
              <div style="font-size:.8em;display:flex;align-items: center;">(0~100)</div>
            </div>
            <div
              style="
                font-size: 1.6em;
                padding: 0 80px;
                display: flex;
                margin-top: 20px;
              "
            >
              <div>整晚平均心率:</div>
              <div>{{ sleepData.avgHeart }} 次/分</div>
            </div>
            <div
              style="
                font-size: 1.6em;
                padding: 0 80px;
                display: flex;
                margin-top: 20px;
              "
            >
              <div>呼吸障碍AHI:</div>
              <div>{{ sleepData.breathingDisorder }}</div>
              <div style="font-size:.8em;display:flex;align-items: center;">(正常范围0-5次/小时)</div>
            </div>
          </div>
          <div style="position: absolute; right: 20px">
            <div style="font-size: 1.6em; padding: 0 80px; display: flex">
              <div>翻身次数:</div>
              <div>{{ sleepData.turnOverCount }} 次</div>
            </div>
            <div
              style="
                font-size: 1.6em;
                padding: 0 80px;
                display: flex;
                margin-top: 20px;
              "
            >
              <div>睡眠总时长:</div>
              <div>{{ sleepData.totalDurationOfSleep }}h</div>
            </div>
            <div
              style="
                font-size: 1.6em;
                padding: 0 80px;
                display: flex;
                margin-top: 20px;
              "
            >
              <div>上床时间:</div>
              <div style="margin-left:5px;"> {{ sleepData.bedTime }}(H:m)</div>
              <!-- <div style="margin-left:5px;" v-if="sleepData.bedTime!=0"> {{ sleepData.bedTime.slice(10,16) }}(H:m)</div> -->
            </div>
            <div
              style="
                font-size: 1.6em;
                padding: 0 80px;
                display: flex;
                margin-top: 20px;
              "
            >
              <div>打鼾次数:</div>
              <div>{{ sleepData.snoreCount }} 次</div>
            </div>
            <div
              style="
                font-size: 1.6em;
                padding: 0 80px;
                display: flex;
                margin-top: 20px;
              "
            >
              <div>整晚平均呼吸:</div>
              <div>{{ sleepData.avgBreathe }} 次/分</div>
            </div>
          </div>
        </div>

        <historyChart style="margin-top: 20px"></historyChart>
      </div>
      <div style="width: 100%; height: 100px; margin-top: 320px">
        <div
          style="
            width: 100%;
            height: 25%;
            display: flex;
            justify-content: center;
            align-items: center;
          "
        >
          <div
            style="width: 3%; height: 40%; background: #218432; margin-left: 1%"
          ></div>
          <div style="margin-left: 0.5%; color: #000; font-size: 1.5em">
            在床
          </div>
          <div
            style="width: 3%; height: 40%; background: #9e4839; margin-left: 1%"
          ></div>
          <div style="margin-left: 0.5%; color: #000; font-size: 1.5em">
            离床
          </div>
          <div
            style="width: 3%; height: 40%; background: #7249b7; margin-left: 1%"
          ></div>
          <div style="margin-left: 0.5%; color: #000; font-size: 1.5em">
            体动
          </div>
          <div
            style="width: 3%; height: 40%; background: #efea6b; margin-left: 1%"
          ></div>
          <div style="margin-left: 0.5%; color: #000; font-size: 1.5em">
            弱呼吸
          </div>
          <div
            style="width: 3%; height: 40%; background: #717543; margin-left: 1%"
          ></div>
          <div style="margin-left: 0.5%; color: #000; font-size: 1.5em">
            重物
          </div>
          <div
            style="width: 3%; height: 40%; background: #4fdadf; margin-left: 1%"
          ></div>
          <div style="margin-left: 0.5%; color: #000; font-size: 1.5em">
            打鼾
          </div>
          <div
            style="width: 3%; height: 40%; background: #ea5f7e; margin-left: 1%"
          ></div>
          <div style="margin-left: 0.5%; color: #000; font-size: 1.5em">
            坐起
          </div>
          <div
            style="width: 3%; height: 40%; background: #999dd4; margin-left: 1%"
          ></div>
          <div style="margin-left: 0.5%; color: #000; font-size: 1.5em">
            睡眠
          </div>
        </div>
        <div style="width: 100%; height: 75%">
          <div
            style="
              width: 100%;
              margin-top: 3%;
              height: 90%;
              padding-left: 6%;
              display: flex;
            "
          >
            <div
              style="width: 1%; height: 100%"
              v-for="(item, index) in statuSarr1"
              :key="index"
              :style="{ background: filter(item) }"
            ></div>
          </div>
        </div>
      </div>
      <span slot="footer" class="dialog-footer">
        <el-button @click="dialogVisible = false">取 消</el-button>
      </span>
    </el-dialog>
    <audio muted controls autoplay ref="audio" class="aud" v-show="false">
      <source :src="mp3url" />
    </audio>
  </div>
</template>

<script>
import qs from "qs";
import { getDeviceDtl } from "@/api/login";
import historyChart from "./historyChart.vue";
export default {
  data() {
    return {
      showTq: false,
      userinfo: {
        temp: "0",
        flag: "0",
        breathe: "0",
        heart: "0",
        rc: false,
      },
      mp3url: "",
      value1: "",
      deviceData: [
        {
          name: "TVOC",
          dw: "mg/m³",
          value: 0,
          type: 1,
        },
        {
          name: "室温",
          dw: "℃",
          value: 0,
          type: 2,
        },
        {
          name: "相对湿度",
          dw: "%",
          value: 0,
          type: 3,
        },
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
      statuSarr: [],
      statuSarr1: [],
      hisData: {
        breathe: 0,
        Heart: 0,
        Heart2: 0,
        Heart3: 0,
        Spo2: 0,
        Dbp: 0,
        Sys: 0,
      },
      heart3: 0,
      TableData: [
        {
          name: "呼吸频率",
          dw: "次/分",
          value: 0,
          type: 1,
          his: 0,
        },
        {
          name: "心率",
          dw: "次/分",
          value: 0,
          type: 2,
          his: 0,
        },
        // {
        //   name: "心率2",
        //   dw: "次/分",
        //   value: 0,
        //   type: 2,
        //   his: 0,
        // },
        // {
        //   name: "心率3",
        //   dw: "次/分",
        //   value: 0,
        //   type: 2,
        //   his: 0,
        // },
        {
          name: "血氧",
          dw: "%",
          value: 0,
          type: 4,
          his: 0,
        },
      ],
      token: "",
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
      dialogVisible: false,
      hmbFlag: false,
      sleepData: {
        awakenCount: 0,
        sleepEff: 0,
        totalDurationOfSleep: 0,
        sleepQuality: 0,
        breathingDisorder: 0,
        turnOverCount: 0,
        asleepTime: 0,
        sleepRhythmPhase: 0,
        snoreCount: 0,
        bedTime:0,
        avgBreathe:0,
        avgHeart:0,
      },
    };
  },
  components: {
    historyChart,
  },
  watch: {
    heart2: {
      handler: function (newVal, oldVal) {
        // if(newVal){
        //   this.TableData[2].value = newVal
        // }else{
        //   this.TableData[2].value = 0
        // }
      },
      immediate: true,
    },
    spo2: {
      handler: function (newVal, oldVal) {
        if (newVal) {
          this.TableData[2].value = newVal;
        } else {
          this.TableData[2].value = 0;
        }
      },
      immediate: true,
    },
  },
  props: {
    // route object
    xueya1: {
      type: String,
      default: "",
    },
    xueya2: {
      type: String,
      default: "",
    },
    heart2: {
      type: String,
      default: "",
    },
    spo2: {
      type: String,
      default: "",
    },
  },
  mounted() {
    this.resize();
    // this.getwebSocket();
    this.getwebSocketCd();
    // this.gethj();
    // this.getData();
    // this.timer1 = setInterval(() => {
    //   this.getData();
    // }, 4000);
    this.getHisechart();
  },
  methods: {
    resize() {
      if (window.innerWidth > 2300) {
        this.showTq = true;
      } else {
        this.showTq = false;
      }
    },
    getHisechart() {
      for (let i = 0; i < 120; i++) {
        if (i < 10) {
          this.statuSarr1.push({ status: 1 });
        } else if (i < 20) {
          this.statuSarr1.push({ status: 5 });
        } else if (i < 25) {
          this.statuSarr1.push({ status: 2 });
        } else if (i < 40) {
          this.statuSarr1.push({ status: 4 });
        } else if (i < 45) {
          this.statuSarr1.push({ status: 7 });
        } else if (i < 95) {
          this.statuSarr1.push({ status: 4 });
        }
      }
    },
    async getData() {
      let deviceid = "6c61fcf54cefbdbc5akbez";
      getDeviceDtl(deviceid).then((res) => {
        this.cbwifi = res;
        // this.TableData[3].value = this.cbwifi[5].value
      });
    },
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
          this.deviceData[0].value = this.devicesInfo.tvoc.value / 100;
          this.deviceData[1].value =
            this.devicesInfo.temperature.value.toFixed(1);
          this.deviceData[2].value = this.devicesInfo.humidity.value.toFixed(1);
          this.deviceData[3].value = this.devicesInfo.co2.value.toFixed(0);
          this.deviceData[4].value = (
            Math.random() * (400 - 380 + 1) +
            380
          ).toFixed(0);
          this.deviceData[5].value = (
            Math.random() * (40 - 20 + 1) +
            20
          ).toFixed(0);
          // this.act();
        });
    },
    getRandom() {
      this.devicesInfo = {
        pm25: {
          value: (Math.random() * (22 - 20 + 1) + 22).toFixed(1),
        },
        tvoc: {
          value: (Math.random() * (0.3 - 0.25 + 1) + 0.3).toFixed(1),
        },
        temperature: {
          value: Math.random() * (22 - 20 + 1) + 22,
        },
        humidity: {
          value: Math.random() * (55 - 50 + 1) + 55,
        },
        co2: {
          value: (Math.random() * (520 - 470 + 1) + 470).toFixed(0),
        },
      };
      this.deviceData[0].value = (
        (Math.random() * (0.3 - 0.25 + 1) + 0.3) /
        10
      ).toFixed(2);
      this.deviceData[1].value = (Math.random() * (22 - 20 + 1) + 22).toFixed(
        1
      );
      this.deviceData[2].value = (Math.random() * (55 - 50 + 1) + 55).toFixed(
        1
      );
      this.deviceData[3].value = (
        Math.random() * (520 - 470 + 1) +
        470
      ).toFixed(0);
    },
    showHis() {
      this.$http.get("http://127.0.0.1:8080/mqtt/clean").then((res) => {
        console.log(res);
      });
      // this.dialogVisible = true
    },
    getDay(day) {
      var today = new Date();
      var targetday_milliseconds = today.getTime() + 1000 * 60 * 60 * 24 * day;
      today.setTime(targetday_milliseconds); //注意，这行是关键代码
      var tYear = today.getFullYear();
      var tMonth = today.getMonth();
      var tDate = today.getDate();
      tMonth = this.doHandleMonth(tMonth + 1);
      tDate = this.doHandleMonth(tDate);
      return tYear + "-" + tMonth + "-" + tDate;
    },
    doHandleMonth(month) {
      var m = month;
      if (month.toString().length == 1) {
        m = "0" + month;
      }
      return m;
    },
    showHis1() {
      var yesterday = this.getDay(-1);
      this.value1 = yesterday
      // 获取随机数数据
      this.getRandomData()
      // 真实数据
      // this.gethisData()

      this.dialogVisible = true;
    },
    getRandomData(){
      let arr = [8,8.1,8.2,8.3,7.4,7.5,7.6,7.7,7.8]
      let arr1 = ['8:10','8:20','8:30','8:40','8:50','9:00','9:10','9:20','9:30','9:40','9:50','10:00','10:10','10:20','10:30']
      this.sleepData =  {
        awakenCount: Math.floor(Math.random() * 3) ,
        sleepEff: this.getRandomInt(90,99),
        totalDurationOfSleep: this.getRandomElement(arr),
        sleepQuality: this.getRandomInt(90,99),
        breathingDisorder: 0,
        turnOverCount: this.getRandomInt(0,7),
        asleepTime: (this.getRandomElement(arr)-7).toFixed(1),
        sleepRhythmPhase: 0,
        snoreCount: this.getRandomInt(200,400),
        bedTime:this.getRandomElement(arr1),
        avgBreathe:this.getRandomInt(12,20),
        avgHeart:this.getRandomInt(70,90),
      }
    },
    getRandomElement(arr) {
    // 生成一个随机索引
          const randomIndex = Math.floor(Math.random() * arr.length);
          // 使用这个随机索引从数组中抽取一个元素
          return arr[randomIndex];
      },
    getRandomInt(min, max) {
        min = Math.ceil(min);
        max = Math.floor(max);
        return Math.floor(Math.random() * (max - min + 1)) + min;
      },
    //获取睡眠历史数据
    gethisData(){
      this.$http
        .get(`http://124.222.15.162:8080/history?date=${this.value1}`)
        .then((res) => {
          if(res.data.code==200){
            this.sleepData = res.data.data;
          }else{
            this.$message.error('该日期无睡眠数据');
          }
        });
    },
    getwebSocket() {
      var _this = this;
      var ws = new WebSocket("ws://127.0.0.1:8080/ws/data");
      // var ws = new WebSocket("ws://192.168.219.168:8080/ws/data");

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
          if (msg.flag == "1") {
            _this.hmbFlag = true;
            //  躺下去触发的
            _this.userinfo.rc = true;
          } else if (msg.flag == "0") {
            //  站起来触发的
            _this.userinfo.rc = false;
            // _this.TableData[0].his = msg.breathe;
            // _this.TableData[1].his = msg.Heart;
            _this.TableData[2].his = msg.Spo2;
            _this.hisData = msg;
            if (_this.hmbFlag) {
              _this.heart3 = _this.cbwifi[5].value;
              _this.hmbFlag = false;
            }
            // _this.hisData = `您上次检测的数据为呼吸频率${msg.breathe}次/分,心率为${msg.Heart}次/分，血氧为${msg.Spo2}%,舒张压/收缩压分别为:${msg.Dbp}/${msg.Sys}mmHg`;
          }
        }
      };
      // 连接关闭的回调函数
      ws.onclose = function () {};
    },
    getwebSocketCd() {
      var _this = this;
      // var ws = new WebSocket("ws://192.168.219.168:8080/ws/tcp");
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
          _this.$emit("emit", _this.statuSarr);
          // console.log(_this.statuSarr);
          _this.TableData[0].value = msg.breath;
          _this.TableData[1].value = msg.heart;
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
            _this.userinfo.rc = true;
          } else if (msg.flag == "0") {
            //  站起来触发的
            _this.userinfo.rc = false;
            _this.TableData[2].his = msg.Spo2;
            _this.hisData = msg;
            if (_this.hmbFlag) {
              _this.heart3 = _this.cbwifi[5].value;
              _this.hmbFlag = false;
            }
          }
        }
      };
      // 连接关闭的回调函数
      ws.onclose = function () {};
    },
  },
};
</script>

<style lang="scss" scoped>
.container {
  width: 100%;
  height: 25%;
}
.lefttop {
  width: 100%;
  height: 100%;
  background: url("../assets/bedroom/top.png") no-repeat;
  background-size: 100% 100%;
  padding: 1%;
}
.ml1 {
  margin-left: 1%;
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
    display: flex;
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
</style>

<style>
.no-header-dialog .el-dialog__header {
  display: none;
}
</style>

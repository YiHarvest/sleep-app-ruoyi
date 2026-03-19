<template>
  <v-scale-screen :fullScreen="true">
    <section class="screen">
      <div class="head">
        <div style='font-size:53px;'> 北京一零一中实验幼儿园</div>
        <div style='margin-top:10px;'> 物联网环境监控平台</div>
      </div>
      <div style="position: absolute;right:0;top:45px">
        <iframe scrolling="no" src="https://widget.tianqiapi.com/?style=tx&skin=banana&fontsize=24&color=fff&city=北京" frameborder="0" width="500" height="100" allowtransparency="true"></iframe>
      </div>
      <div style="position: absolute;left:50px;top:40px">
        <img
                    src="~@/assets/kindergartenScreen/daochu1.png"
                    style="width: 141px; height: auto;cursor: pointer;"
                    @click="openExport"
                  />
      </div>
      <div class="center">
        <div class="leftbox">
          <div class="headbox" >
            <div class="titlebox">消杀剂量</div>
            <!-- <div class="titlebox">消杀剂量[{{ percentage.currentJL }}mJ/cm²]</div> -->

          </div>
          <div class="chartbox" style="position: relative;display:flex;justify-content: center;align-items: center;">
            <!-- <el-popover
                    placement="top"
                    width="200"
                    trigger="click"

                    content="消毒达标线数据来源:《紫外线消毒技术规范》。文件编号：WS/T367-2012">
                    <i slot="reference" class="el-icon-info" style="font-size:24px;color:#fff;position: absolute;bottom:70px;right:8px;z-index:9999"></i>
                  </el-popover>
            <barChart ref="jdChart"></barChart> -->
            <div style="position: absolute;left:8px;top:120px;display:flex;align-items: center;color:#fff;font-size:21px;">
              <div style="width:40px;height:20px;background:#20A0FF;"></div>
              <div style="margin-left:10px">超过 {{ devicearr.num1 }}%</div>
            </div>
            <div style="position: absolute;left:8px;top:80px;display:flex;align-items: center;color:#fff;font-size:21px;">
              <div style="width:40px;height:20px;background:#2EC8D5;"></div>
              <div style="margin-left:10px">已完成 {{ devicearr.num2 }}%</div>
            </div>
            <div style="position: absolute;left:8px;top:40px;display:flex;align-items: center;color:#fff;font-size:21px;">
              <div style="width:40px;height:20px;background:#fff;"></div>
              <div style="margin-left:10px">待完成 {{ devicearr.num3 }}%</div>
            </div>
            <el-progress  type="circle" :percentage="percentage.jiliang" :stroke-width="18" :width="200" color="#2EC8D5" :format="format1"></el-progress>
            <el-progress  type="circle" :percentage="percentage.jiliang2" define-back-color = 'transparent':show-text = 'false' :stroke-width="18" :width="200" color="#20A0FF" style="position: absolute;" v-if="percentage.jiliang>100"></el-progress>
            <el-popover
                    placement="top"
                    width="250"
                    trigger="click"

                    content="紫外消毒达标剂量为每半小时600mJ/cm²，数据来源：《紫外线消毒技术规范》。文件编号：WS/T367-2012">
                    <i slot="reference" class="el-icon-info" style="font-size:30px;color:#fff;position: absolute;bottom:0px;right:14px;"></i>
                  </el-popover>
            <!-- <div style="position: absolute;bottom:00px;font-size:19px;color:#fff;right:5px">达标剂量600mJ/cm²（30分钟）</div> -->
          </div>
        </div>
        <div class="leftbox1">
          <div class="headbox">
            <div class="titlebox">设备运行情况</div>
          </div>
          <div style="width:100%;height:60%;border-bottom:1px solid #38B7E4;display:flex;flex-wrap: wrap;overflow-y: hidden;padding-bottom:20px;">
            <div @click='changeCurrentclass(index)' :class='{currentclass:currentIndex==index}' style="width:28.7%;height:40px;border-radius:4px;background: #2279B5;margin:10px 0 0 20px;cursor: pointer;color:#fff;display: flex;justify-content: center;font-size:23px;align-items: center;" v-for="(item,index) in classList" :key="index">
              {{ item.name }}
            </div>
          </div>
          <div style="width:100%;height:33%;display:flex; flex-wrap: wrap;padding-top:10px;padding-left:40px;">
            <div style="width:50%;height:25%;color:#fff;font-size:23px;display: flex;" v-for="(item,index) in currentDeviceArr">
               <div v-if="item.status[0].value&&item.online">
                  <img
                    src="~@/assets/kindergartenScreen/on.png"
                    style="width: 27px; height: auto"
                  />
               </div>
               <div v-else-if="!item.online">
                <img
                    src="~@/assets/kindergartenScreen/off.png"
                    style="width: 27px; height: auto"
                  />
               </div>
               <div v-else>
                <img
                    src="~@/assets/kindergartenScreen/off.png"
                    style="width: 27px; height: auto"
                  />
               </div>
               <div style="margin:0 5px">
                {{ item.deviceName }}:
               </div>
               <div v-if="!item.online">离线</div>
               <div v-else-if="item.status[0].value">开机</div>
               <div v-else>关机</div>
            </div>
          </div>
          <!-- <div class="chartbox">
            <div style="width:100%;height:35%;font-size:23px">
              <div
              v-for="(item, index) in currentDeviceArr"
              :key="index"
              style="color: #fff; display: flex; padding: 5px 20px;align-items: center;"
            >
              {{ item.deviceName }}:
              <div class="zt" v-if="item.status[0].value"> </div>
              <div class="zt1" v-else> </div>
              <div v-if="item.status[0].value">开机</div>
              <div v-else>关机</div>
            </div>
            
            </div>
           <div style="width:100%;height:72%;overflow: hidden;">
             <ziwaiChart></ziwaiChart>
          </div>
          </div> -->
        </div>
        <div class="rightbox">
          <div class="headbox">
            <div class="titlebox">消杀时长</div>
          </div>
          <div class="chartbox" style='display:flex;justify-content: center;align-items: center;position: relative;'>
            <!-- <xsChart ref="xsChart"></xsChart> -->
            <div style="position: absolute;left:8px;top:10px;display:flex;align-items: center;color:#fff;font-size:18px;">
              <div style="width:30px;height:15px;background:#2EC8D5;"></div>
              <div style="margin-left:10px">设定消毒时间:1320分钟</div>
            </div>
            <div style="position: absolute;left:8px;top:40px;display:flex;align-items: center;color:#fff;font-size:18px;">
              <div style="width:30px;height:15px;background:#fff;"></div>
              <div style="margin-left:10px">剩余时间:{{percentage.leftTime}}分钟</div>
            </div>
            <el-progress  type="circle" :percentage="percentage.time" :stroke-width="18" :width="200" color="#2EC8D5" :format="format"></el-progress>
             <!-- <div style="position: absolute;bottom:00px;font-size:19px;color:#fff;right:5px">*四台设备</div> -->
             <el-popover
                    placement="top"
                    width="250"
                    trigger="click"

                    content="*4台上层空气消毒器开机时间之和">
                    <i slot="reference" class="el-icon-info" style="font-size:30px;color:#fff;position: absolute;bottom:0px;right:14px;"></i>
                  </el-popover>
          </div>
        </div>
      </div>
      <div class="bottom">
        <div class="btleft" v-if="showco2">
          <!-- <div class="headbox">
            <div class="titlebox1">光照和室内噪音强度统计</div>
          </div>
          <div class="co2tvoc">
            <div class="co2">
              <div class="chartbox1">
                <co2Chart ref="co2Chart"></co2Chart>
              </div>
            </div>
            <div class="tvoc">
              <div class="chartbox1">
                <tvocChart ref="tvocChart"></tvocChart>
              </div>
            </div>
          </div> -->
          <div class="tj1">
            <div class="headbox">
              <div class="titlebox">室内照度</div>
            </div>
            <div class="chartbox">
              <co2Chart ref="co2Chart"></co2Chart>
            </div>
          </div>
          <div class="tj2">
            <div class="headbox">
              <div class="titlebox">噪音强度</div>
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
              <div class="titlebox">室内实时环境参数</div>
            </div>
            <div class="hjcs" >
              <div class="headhx">
                <div class="hjbl">
                  <div class="leftimg">
                    <img src="~@/assets/device/guangzhao.png" />
                  </div>
                  <div class="right">
                    <div class="pm25">光照强度</div>
                    <div class="ugm3">
                      <span style="font-size: 25px">{{ deviceList.lux }}</span>
                      <span style="margin-left: 2px">Lux</span>
                    </div>
                  </div>
                  <el-popover
                    placement="top"
                    width="200"
                    trigger="click"

                    content="幼儿园教室合适光照范围为300-500Lux，超过范围将影响儿童学习效果。">
                    <i slot="reference" class="el-icon-info" style="font-size:30px;color:#fff;position: absolute;bottom:15px;right:8px;"></i>
                  </el-popover>

                </div>
                <div class="hjbl">
                  <div class="leftimg">
                    <img src="~@/assets/device/zaoying.png" />
                  </div>
                  <div class="right">
                    <div class="pm25">噪声强度</div>
                    <div class="ugm3">
                      <span style="font-size: 25px">{{ deviceList.db }}</span>
                      <span style="margin-left: 2px">dB</span>
                    </div>
                  </div>
                  <el-popover
                    placement="top"
                    width="200"
                    trigger="click"

                    content="幼儿园教室合适噪音水平为50dB以下">
                    <i slot="reference" class="el-icon-info" style="font-size:30px;color:#fff;position: absolute;bottom:15px;right:8px;"></i>
                  </el-popover>
                </div>
                <div class="hjbl">
                  <div class="leftimg">
                    <img src="~@/assets/device/co2.png" />
                  </div>
                  <div class="right">
                    <div class="pm25">CO₂浓度</div>
                    <div class="ugm3">
                      <span style="font-size: 25px">{{ deviceList.co2 }}</span>
                      <span style="margin-left: 2px">ppm</span>
                    </div>
                  </div>
                  <el-popover
                    placement="top"
                    width="200"
                    trigger="click"

                    content="幼儿园教室CO₂浓度应为1000ppm以下">
                    <i slot="reference" class="el-icon-info" style="font-size:30px;color:#fff;position: absolute;bottom:15px;right:8px;"></i>
                  </el-popover>
                </div>
              </div>
              <div class="btmhx">
                <div class="hjbl">
                  <div class="leftimg">
                    <img
                      src="~@/assets/device/wendu.png"
                      style="width: 30px !important"
                    />
                  </div>
                  <div class="right">
                    <div class="pm25">温度</div>
                    <div class="ugm3">
                      <span style="font-size: 25px" v-if="!showLixian">{{
                        (deviceList.temp / 100).toFixed(1)
                      }}</span>
                      <span  style="font-size: 25px" v-else>0</span>
                      <span style="margin-left: 2px">℃</span>
                    </div>
                  </div>
                  <el-popover
                    placement="top"
                    width="200"
                    trigger="click"

                    content="幼儿园教室合适温度应在18-24℃之间">
                    <i slot="reference" class="el-icon-info" style="font-size:30px;color:#fff;position: absolute;bottom:15px;right:8px;"></i>
                  </el-popover>
                </div>
                <div class="hjbl">
                  <div class="leftimg">
                    <img src="~@/assets/device/shidu.png" />
                  </div>
                  <div class="right">
                    <div class="pm25">湿度</div>
                    <div class="ugm3">
                      <span style="font-size: 25px" v-if="!showLixian">{{
                        (deviceList.humidity / 100).toFixed(1)
                      }}</span>
                      <span style="font-size: 25px" v-else>0</span>
                      <span style="margin-left: 2px">%</span>
                    </div>
                  </div>
                  <el-popover
                    placement="top"
                    width="200"
                    trigger="click"

                    content="幼儿园教室合适湿度在40-60%之间">
                    <i slot="reference" class="el-icon-info" style="font-size:30px;color:#fff;position: absolute;bottom:15px;right:8px;"></i>
                  </el-popover>
                </div>
                <div class="hjbl">
                  <div class="leftimg">
                    <img src="~@/assets/device/PM2.5.png" />
                  </div>
                  <div class="right">
                    <div class="pm25">PM2.5</div>
                    <div class="ugm3">
                      <span style="font-size: 25px">{{ deviceList.pm25 }}</span>
                      <span style="margin-left: 2px">μg/m³</span>
                    </div>
                  </div>
                  <el-popover
                    placement="top"
                    width="200"
                    trigger="click"

                    content="幼儿园教室PM2.5值应该在35μg/m³以下">
                    <i slot="reference" class="el-icon-info" style="font-size:30px;color:#fff;position: absolute;bottom:15px;right:8px;"></i>
                  </el-popover>
                </div>
              </div>
              <div class="btmhx">
                <!-- <div class="hjbl">
                  <div class="leftimg">
                    <img src="~@/assets/device/hcho.png" />
                  </div>
                  <div class="right">
                    <div class="pm25">甲醛浓度</div>
                    <div class="ugm3">
                      <span style="font-size: 25px">{{ deviceList.ch2o }}</span>
                      <span style="margin-left: 2px">μg/m³</span>
                    </div>
                  </div>
                  <el-popover
                    placement="top"
                    width="200"
                    trigger="click"

                    content="幼儿园教室甲醛浓度应在300μg/m³以下">
                    <i slot="reference" class="el-icon-info" style="font-size:30px;color:#fff;position: absolute;bottom:15px;right:8px;"></i>
                  </el-popover>
                </div>
                <div class="hjbl">
                  <div class="leftimg">
                    <img src="~@/assets/device/tvoc.png" />
                  </div>
                  <div class="right">
                    <div class="pm25">tVOCs</div>
                    <div class="ugm3">
                      <span style="font-size: 25px">{{ deviceList.tvoc }}</span>
                      <span style="margin-left: 2px">μg/m³</span>
                    </div>
                  </div>
                  <el-popover
                    placement="top"
                    width="200"
                    trigger="click"

                    content="幼儿园教室TVOC浓度应在600μg/m³以下">
                    <i slot="reference" class="el-icon-info" style="font-size:30px;color:#fff;position: absolute;bottom:15px;right:8px;"></i>
                  </el-popover>
                </div>


                <div class="hjbl">
                  <div class="leftimg">
                    <img src="~@/assets/device/pm0.1.png" />
                  </div>
                  <div class="right">
                    <div class="pm25">PM0.1</div>
                    <div class="ugm3">
                      <span style="font-size: 25px">{{ deviceList.pm01 }}</span>
                      <span style="margin-left: 2px">μg/m³</span>
                    </div>
                  </div>
                  <el-popover
                    placement="top"
                    width="200"
                    trigger="click"

                    content="暂无适用标准">
                    <i slot="reference" class="el-icon-info" style="font-size:30px;color:#fff;position: absolute;bottom:15px;right:8px;"></i>
                  </el-popover>
                </div> -->
                
              </div>
            <div  style="color:yellow;margin-top:10px;margin-left:20px;display: flex;justify-content: center;align-items: center;position: absolute;bottom:150px;left:40px" v-if="showLixian">
              当前数据已经30分钟内未上报，请检查传感器是否处于断网状态
            </div>
            <div style="color:#fff;margin-top:10px;margin-left:20px;display: flex;justify-content: center;align-items: center;position: absolute;bottom:100px;right:10px;">
              点击
              <i slot="reference" class="el-icon-info" style="font-size:30px;color:#fff;"></i>
              可以查看各项参数指标的参考范围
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
              <div class="titlebox">二氧化碳浓度</div>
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
        :append-to-body="true">
        <div style="width:100%;min-height:500px;">
          <div style="width:100%;height:120px;margin-top:20px;position: relative;background: #fff;border-radius: 4px;padding:0 40px;display:flex;align-items: center;" v-for="(item,index) in tableData" :key="index">
            <img src="~@/assets/device/pdf.png" />
            <div style="color:#000;margin:0 20px;">
              <div style="font-size:24px;font-weight:600">{{ item.fileName }}</div>
              <div style="margin-top:5px;font-size:20px;">{{ item.createTime.replace('T','  ')}}</div>
            </div>
            <div style="position: absolute;right:40px;cursor: pointer;" @click="downLoad(item)">
              <img src="~@/assets/device/download.png" style="position: relative;top:4px;"/>
              <span style="font-size:20px;color:#21C3FF;margin-left:30px;font-weight:700">下  载</span>
            </div>
          </div>
          <div style="width:100%;height:100px;display: flex;justify-content: center;align-items: center;">
            <el-pagination
              background
              layout="prev, pager, next"
              @current-change="handleCurrentChange"
              :current-page="page.pageNo"
              :total="page.total"
              :page-size="page.pageSize">
            </el-pagination>
          </div>
        </div> 
        <div  style="position: relative;width:100%;height:40px">
          <el-button @click="dialogVisible = false" style="position:absolute;right:20px;">取 消</el-button>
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
import {
  durationStatistics,
  getSevenStatistics,
  ScreenList,
  getDtitDeviceInfo,
  deviceStatusList,
  screenFileList
} from "@/api/login";
import "../home/home/ezuikit.js";
export default {
  data() {
    return {
      showco2: true,
      videotoken: "",
      player5: null,
      dialogVisible:false,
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
      currentclassName: "",
      currentIndex: 0,
      currentClass: {},
      currentHjdevice: "",
      uvcdevice: "",
      uvcIndex: 0,
      uvcList: [],
      timer1: null,
      intervalId:null,
      timer2: null,
      Devicearr: [],
      currentDeviceArr: [],
      classList:[],
      showLixian:false,
      percentage:{
        time:0,
        jiliang:0,
        currentTime:0,
        currentJL:0,
        jiliang2:0,
        leftTime:0
      },
      page:{
        pageNo:1,
        pageSize:3,
        total:0,
        parentId:2 
      },
      tableData:[],
      devicearr:{
        num1:0,
        num2:0,
        num3:0
      },
    };
  },
  components: {
    barChart,
    xsChart,
    sdChart,
    wdChart,
    co2Chart,
    tvocChart,
    ziwaiChart
  },
  mounted() {
    if (window.player5) {
      window.player5 = null;
    }
    this.getScreenList();
    this.intervalId = setInterval(() => {
      // 刷新页面的逻辑，例如重新加载数据
      this.refreshPage();
    }, 1000*60*60*2); // 
  },
  beforeDestroy() {
    if (window.player5) {
      window.player5.stop();
      window.player5 = null;
    }
    if (this.intervalId) {
        clearInterval(this.intervalId);
      }
  },
  destoryed() {},
  methods: {
    refreshPage(){
      window.location.reload()
    },
    getinfo() {
      var _this = this;
      // durationStatistics(this.aa[this.uvcIndex]).then((res) => {
      durationStatistics(this.currentClass['uvLight']).then((res) => {
        let obj = res.data
        const keys = Object.keys(obj);
        const lastKey = keys[keys.length - 1];
        const lastValue = obj[lastKey];
        let value = +lastValue.morningCount + +lastValue.afternoonCount
        _this.percentage.time = +((value / (4*5.5*60))*100).toFixed(1)
        _this.percentage.jiliang = +(720/30*value/4/6600*100).toFixed(1)
        _this.percentage.currentJL = (_this.percentage.jiliang*66).toFixed(0)
        _this.percentage.currentTime = +value
        _this.percentage.leftTime = 1320 - _this.percentage.currentTime
        // _this.percentage.jiliang = +125
        // _this.percentage.currentTime = 1320
        // _this.percentage.currentJL = 7920
        // _this.percentage.time=100
        // _this.percentage.leftTime = 0
        if(+_this.percentage.jiliang>100){
          _this.percentage.jiliang2 = +_this.percentage.jiliang-100
          _this.devicearr.num1 =  _this.percentage.jiliang2.toFixed(1)
          _this.devicearr.num2 = 100
          _this.devicearr.num3 = 0
        }else{
          _this.devicearr.num1 = 0
          _this.devicearr.num2 =  _this.percentage.jiliang.toFixed(1)
          _this.devicearr.num3 = (100 -  _this.percentage.jiliang).toFixed(1)
        }
        // _this.$refs.xsChart.setChart(Object.values(res.data));
        // _this.$refs.jdChart.setChart(Object.values(res.data));
      });
    },
    openExport(){
      let params = {
         ...this.page,
      }
      this.dialogVisible = true
      screenFileList(params).then(res=>{
        this.page.total = res.data.total
        this.tableData = res.data.records
        // console.log(res.data.records)
      })
    },
    handleCurrentChange(item){
      this.page.pageNo  = item
      this.openExport()
    },
    downLoad(item){
       window.open(item.fileUrl)
    },
    getSeven() {
      var _this = this;
      getSevenStatistics(this.currentHjdevice).then((res) => {

        _this.$refs.wdChart.setChart(res.data.temperatureList,res.data.humidityList);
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
          this.getDeviceList(this.currentIndex)
          // },1000)
        }, 120000);
        // setInterval(() => {
        //   if (this.uvcIndex == this.uvcList.length - 1) {
        //     this.uvcIndex = 0;

        //   } else {
            
        //     this.uvcIndex++;
        //   }
        //   this.initUvc();
        //   // },6000)
        // }, 60000);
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
    changeCurrentclass(i){
      this.currentIndex = i
      this.interPlay();
      this.initUvc();
      this.getDeviceList(i)
    },
    initUvc() {
      clearInterval(this.timer2);
      this.timer2 = null;
      this.uvcdevice = this.uvcList[this.uvcIndex];
      this.getinfo();
    },
    getDeviceList(index) {
      // this.classList.forEach((item) => {
      //   let deviceList = JSON.parse(item.devicesDetail);
      //   let uvLight = deviceList.uvLight;
      //   let data = uvLight.join(",");
      //   deviceStatusList(data).then((res) => {
      //     this.Devicearr.push({ name: item.name, array: res.data });
      //   });
      // });
      console.log(this.classList[index])
       let deviceList = JSON.parse(this.classList[index].devicesDetail);
       let uvLight = deviceList.uvLight;
       let data = uvLight.join(",");
       deviceStatusList(data).then((res) => {
        this.currentDeviceArr  = res.data
        });
      // this.getCurrentDevice();
    },
    getCurrentDevice() {
      // setInterval(() => {
      //   this.currentDeviceArr = this.Devicearr.filter((item) => {
      //     return item.name == this.currentclassName;
      //   });

      //   this.currentDeviceArr = this.currentDeviceArr[0].array;
      // // }, 100000);
      // }, 10000);
    },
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
      }, 70000);
      this.getDevice();
      this.getSeven();
    },
    format(){

        return  this.percentage.currentTime + '分钟'

    },

    format1(){

      return this.percentage.currentJL  + 'mJ/cm²'

      },
    getDevice() {
      // 获取环境参数
      // this.$http
      //   .get(
      //     "https://service.datatellit.com/open/lte/sensor?extzoneid=639&seq=1")
      //   .then((res) => {
      //     this.deviceList = res.data.data
      //   });
      getDtitDeviceInfo(this.currentHjdevice).then((res) => {
        let flag = this.timeDifference(res.data.data.createdAtFormat)
        if(flag){
          this.deviceList = res.data.data;
          this.showLixian = false
        }else{
          this.showLixian = true
        }
      });
    },
     timeDifference(startTime) {
        var startDate = new Date(startTime);
        var endTime = new Date();
        // 计算两个时间点之间的毫秒差
        var timeDifferenceInMilliseconds = endTime.getTime() - startDate.getTime();
        // 将毫秒差转换为分钟
        var minutesDifference = Math.round(timeDifferenceInMilliseconds / 60000);
        if(minutesDifference>30){
          return false
        }else{
          return true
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
*{
  font-family:'等线' !important
}
.el-progress__text{
  color:#fff !important;
  font-size:38px !important;
}
.el-dialog__title{
  font-weight: 700 !important;
  font-size:26px;
}
.el-dialog__header{
  background:#F0F0F0;
  border-bottom:1px solid rgba(0,0,0,.2);
  height:60px;
}
.el-dialog__body{
  background:#F0F0F0;
}
.el-progress__text{
  font-size:24px !important;font-weight:700
}
</style>
<style lang="scss" scoped>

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
        background-size:100% 100%;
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
        background-size:100% 100%;
      }
      .tj2 {
        margin-top: 30px;
        width: 568px;
        height: 250px;
        background: url("~@/assets/kindergartenScreen/kuang3.png") no-repeat;
        background-size:100% 100%;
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
    background-size:100% 100%;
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
    background-size:100% 100%;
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
    padding-top:10px;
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
  height:23px;
  background: green;
  border-radius: 50%;
  margin:0 10px;
}

.zt1 {
  display: block;
  width: 23px;
  height:23px;
  background: red;
  border-radius: 50%;
  margin:0 10px;
}
.currentclass{
  background: #3BBEE9;
  border:2px solid #01FBF8;
}
</style>

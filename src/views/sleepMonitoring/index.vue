<template>
  <section class="containerC">
    <div style="width: 10%; height: 100%">
      <el-menu
        default-active="4"
        class="el-menu-vertical-demo"
        background-color="#545c64"
        text-color="#fff"
        active-text-color="#ffd04b"
        style="height: 100%"
        @select="selectMenu"
      >
        <el-menu-item index="2">
          <i class="el-icon-menu"></i>
          <span slot="title">设备管理</span>
        </el-menu-item>
        <el-menu-item index="3">
          <i class="el-icon-setting"></i>
          <span slot="title">设备预警</span>
        </el-menu-item>
        <el-menu-item index="4">
          <i class="el-icon-picture-outline-round"></i>
          <span slot="title">睡眠带监测</span>
        </el-menu-item>
      </el-menu>
    </div>
    <div style="height: 100%; width: 90%; padding: 20px 20px 0 20px">
      <div
        style="width: 100%; height: 40px; margin-bottom: 20px; display: flex"
      >
      <!-- <el-input v-model="query.deviceName" style="width:250px;" placeholder="请输入设备名称" clearable ></el-input>
      <el-input v-model="query.uuid" style="width:250px;margin-left:20px" placeholder="请输入设备uuid" clearable ></el-input>
      <el-date-picker
        v-model="value2"
        type="datetimerange"
        align="right"
        start-placeholder="开始日期"
        end-placeholder="结束日期"
        :default-time="['00:00:00', '23:59:59']"
        @change="changeData"
        style="margin-left:20px"
        value-format="yyyy-MM-dd HH:mm:ss">
      </el-date-picker> -->
        <el-button type="primary" @click="getDevice">查询</el-button>
    </div>
      <el-table
        ref="multipleTable"
        :data="tableData"
        tooltip-effect="dark"
        style="width: 100%"
        height="600px"
        border
        :row-key="(row) => row.id"
      >
        <el-table-column  prop="deviceNo" label="设备编号" width="200" align="center">
        </el-table-column>
        <el-table-column  prop="sourceName" label="来源信息" width="200" align="center">
        </el-table-column>
        <el-table-column
          prop="bindUserId"
          label="绑定用户id"
          align="center"
        >
        </el-table-column>
        <el-table-column label="设备是否工作" align="center">
          <template slot-scope="scope">
            {{scope.row.working?'是':'否'}}
          </template>
        </el-table-column>
        <el-table-column label="操作" align="center">
          <template slot-scope="scope">
            <el-button
              size="mini"
              type="text"
              @click="detailInfo(scope.row)"
             
            >详情</el-button>
            </template>
        </el-table-column>
      </el-table>
      <div style="width:100%;height:100px;display: flex;justify-content: center;align-items: center;">
            <el-pagination
              background
              layout="prev, pager, next"
              @current-change="handleCurrentChange"
              :current-page="page.pageNum"
              :total="page.total"
              :page-size="page.pageSize">
            </el-pagination>
      </div>
    </div>
    <el-dialog
      title="睡眠带详情"
      :visible.sync="dialogVisible"
      width="70%"
      >
      <div style="margin-bottom:40px;">
        <el-date-picker
          v-model="value1"
          type="date"
          format="yyyy-MM-dd"
          value-format="yyyy-MM-dd"
          @change="change"
          placeholder="选择日期">
        </el-date-picker>
        <el-button type="primary" style="margin-left:20px;" @click="getsleepData">查询</el-button>
      </div>
      <div style="display: flex;">
        <div style="width:50%;min-height:500px;display: flex;justify-content: center;align-items: center;">
          <echarts ref="echarts"></echarts>
        </div>
        <div style="width:50%;min-height:500px;font-size:18px;padding-right:150px;padding-top:100px;">
        <div style="display: flex;align-items: center;justify-content: space-between">
          <div>睡眠总时长: {{ sleepData.totalDurationOfSleep }}小时</div>
          <div>睡眠效率: {{ sleepData.sleepEff }}%</div>
        </div>
        <div style="display: flex;align-items: center;justify-content: space-between;margin-top:15px;">
          <div>入睡时长:  {{ sleepData.asleepTime }}</div>
          <div>翻身次数:  {{ sleepData.turnOverCount }}次</div>
        </div>
        <div style="display: flex;align-items: center;justify-content: space-between;margin-top:15px;">
          <div>上床时间:  {{ sleepData.bedTime }}</div>
          <div>睡眠质量:  {{ sleepData.sleepQuality }}分</div>
        </div>
        <div style="display: flex;align-items: center;justify-content: space-between;margin-top:15px;">
          <div>夜起次数:  {{ sleepData.awakenCount }}次</div>
          <div>整晚平均呼吸:  {{ sleepData.avgBreath }}次/分</div>
        </div>
        <div style="display: flex;align-items: center;justify-content: space-between;margin-top:15px;">
          <div>打鼾次数:  {{ sleepData.snoreCount }}次</div>
          <div>整晚平均心率:  {{ sleepData.avgHeart }}次/分</div>
        </div>
        <div style="display: flex;align-items: center;justify-content: space-between;margin-top:15px;">
          <div>呼吸障碍AHI:  {{ sleepData.breathingDisorder }}次 （正常范围0-5次/小时）</div>
        </div>
        </div>
      </div>

      <span slot="footer" class="dialog-footer">
        <el-button @click="dialogVisible = false">取 消</el-button>
      </span>
    </el-dialog>
  </section>
</template>

<script>
import { sleepDeviceSleepDeviceList ,sleepDeviceGetSleepData} from "@/api/login";
import echarts from './echarts.vue'
export default {
  name: "",
  props: {},
  data() {
    return {
      tableData: [],
      query: {
        uuid: "",
        deviceName: "",
        startTime: "",
        endTime: "",
      },
      page:{
        pageNum:1,
        pageSize:10,
        total:0
      },
      value1:'',
      sleepData:{
        totalDurationOfSleep:0,
        sleepEff:0,
        asleepTime:0,
        turnOverCount:0,
        bedTime:0,
        sleepQuality:0,
        awakenCount:0,
        avgBreath:0,
        snoreCount:0,
        avgHeart:0,
        breathingDisorder:0,
        deepSleep:0,
        sleepWeak:0,
        lightSleep:0,
        sleepRem:0,
      },
      dialogVisible:false,
      pickerOptions: {
          shortcuts: [{
            text: '最近一周',
            onClick(picker) {
              const end = new Date();
              const start = new Date();
              start.setTime(start.getTime() - 3600 * 1000 * 24 * 7);
              picker.$emit('pick', [start, end]);
            }
          }, {
            text: '最近一个月',
            onClick(picker) {
              const end = new Date();
              const start = new Date();
              start.setTime(start.getTime() - 3600 * 1000 * 24 * 30);
              picker.$emit('pick', [start, end]);
            }
          }, {
            text: '最近三个月',
            onClick(picker) {
              const end = new Date();
              const start = new Date();
              start.setTime(start.getTime() - 3600 * 1000 * 24 * 90);
              picker.$emit('pick', [start, end]);
            }
          }],
        },
        value2: '',
        deviceId:''
    };
  },
  components: {

    echarts
  },
  methods: {
    getDevice() {
      var query = this.removePropertyofnull(this.query)
      sleepDeviceSleepDeviceList({...this.page}).then((res) => {
          this.tableData = res.data.records
          this.page.total = res.data.total
        });


    },
    reset(){
      this.sleepData={
        totalDurationOfSleep:0,
        sleepEff:0,
        asleepTime:0,
        turnOverCount:0,
        bedTime:0,
        sleepQuality:0,
        awakenCount:0,
        avgBreath:0,
        snoreCount:0,
        avgHeart:0,
        breathingDisorder:0,
        deepSleep:0,
        sleepWeak:0,
        lightSleep:0,
        sleepRem:0,
      }
    },
    removePropertyofnull(obj){
      Object.keys(obj).forEach(item=>{
        if(!obj[item])  delete obj[item]
      })
      return obj;
    },
    detailInfo(row){
      this.value1 = this.getDay(-1, '-') // 2022-8-30
      this.deviceId = row.deviceId
      this.getsleepData()
      this.dialogVisible = true
    },
    getsleepData(){
      sleepDeviceGetSleepData({deviceId:this.deviceId,date:this.value1}).then(res=>{
        if(res.data){
          this.sleepData = res.data
        }else{
          this.reset()
        }
        this.$refs.echarts.setChart(res.data)

      })
    },
    changeData(){
      console.log(this.value2)
      if(!this.value2){
        this.query.startTime = ''
        this.query.endTime = ''
      }else{
        
        this.query.startTime = this.value2[0]
        this.query.endTime = this.value2[1]
      }
    },
    change(data){
       console.log(data)
    },
    getDay(num, str){
        var today = new Date();
        var nowTime = today.getTime();
        // 毫秒数
        var ms = 24 * 3600 * 1000 * num;
        today.setTime(parseInt(nowTime + ms));
        var year = today.getFullYear();
        var month = (today.getMonth() + 1).toString();
        if(month<10){
          month = '0' + month;
        }
        var day = today.getDate().toString();
        if(day<10){
          day = '0' + day;
        }
        return year + str + month + str + day;
    },
    timestampToYMDHMS(timestamp) {
        const date = new Date(timestamp);
        const year = date.getUTCFullYear();
        const month = ('0' + (date.getUTCMonth() + 1)).slice(-2); // 月份是从0开始的
        const day = ('0' + date.getUTCDate()).slice(-2);
        const hours = ('0' + date.getUTCHours()).slice(-2);
        const minutes = ('0' + date.getUTCMinutes()).slice(-2);
        const seconds = ('0' + date.getUTCSeconds()).slice(-2);
        return `${year}-${month}-${day}`;
      },
    handleCurrentChange(item){
      this.page.pageNum  = item
      this.getDevice()
    },
    selectMenu(index) {
      if (index == 2) {
        this.$router.push("/deviceControl");
      } else if (index == 3) {
        this.$router.push("/equipmentWarning");
      }else if(index==4){
        this.$router.push('/sleepMonitoring')
      }
    },
  },
  mounted() {
    this.getDevice()
  },
};
</script>

<style lang="scss" scoped>
.containerC {
  width: 100%;
  height: 100%;
  display: flex;
}
.circle {
  width: 25px;
  height: 25px;
  border-radius: 50%;
  background-color: #30d985;
}
.gray {
  background: gray;
}
</style>

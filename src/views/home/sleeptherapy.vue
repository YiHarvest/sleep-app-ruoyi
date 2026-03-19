<template>
  <section class="sleeptherapy">
    <div class="head" @click="jumpSleep">
      <div class="title2">数据统计与睡眠评估</div>
    </div>
    <div class="containerBtm">
      <div class="leftcontainer">
        <div class="topDiv">
          <div class="titleCommon">
            睡眠质量统计
            <img
              src="~@/assets/home/line.png"
              style="
                height: 6px;
                width: 42%;
                position: absolute;
                left: 25px;
                top: 65px;
              "
            />
            <el-date-picker
              v-model="value1"
              type="date"
              format="yyyy-MM-dd"
              value-format="yyyy-MM-dd"
              placeholder="选择日期"
              style="margin-left: 10px"
              @change="getAllData"
            >
            </el-date-picker>
          </div>
          <div class="btmDivL">
            <ltop ref="ltop"></ltop>
          </div>
        </div>
        <div class="btmDiv">
          <div class="titleCommon">
            睡眠效率统计<img
              src="~@/assets/home/line.png"
              style="
                height: 6px;
                width: 42%;
                position: absolute;
                left: 25px;
                top: 65px;
              "
            />
          </div>
          <div class="btmDivL">
            <lbottom ref="lbottom"></lbottom>
          </div>
        </div>
      </div>
      <div class="centercontainer">
        <div class="centerDiv">
          <chat ref="centerC" @callback="emitDialogopen"></chat>
        </div>
      </div>
      <div class="rightcontainer">
        <div class="topDivR">
          <div class="titleCommon">
            睡眠质量自评统计分析<img
              src="~@/assets/home/line.png"
              style="
                height: 6px;
                width: 42%;
                position: absolute;
                left: 25px;
                top: 65px;
              "
            />
          </div>
          <div class="btmDivL">
            <rtop ref="rtop"></rtop>
          </div>
        </div>
        <div class="btmDivR">
          <div class="titleCommon">
            匹兹堡睡眠质量指数<img
              src="~@/assets/home/line.png"
              style="
                height: 6px;
                width: 42%;
                position: absolute;
                left: 25px;
                top: 65px;
              "
            />
            <el-button type="primary" style="margin-left: 20px" @click="search"
              >每日调查</el-button
            >
            <el-button
              type="primary"
              style="margin-left: 20px"
              @click="gitHistory"
              >问卷历史</el-button
            >
          </div>
          <div class="btmDivL">
            <rbottom ref="rbottom"></rbottom>
          </div>
        </div>
      </div>
    </div>
    <el-dialog
      title="问卷结果"
      :visible.sync="dialogwenjuan"
      width="80%"
      :close-on-click-modal="false"
    >
      <div style="min-height: 500px; padding: 0 20px 80px 20px">
        <el-table
          :data="tableData"
          stripe
          border
          style="width: 100%"
          max-height="650"
        >
        <el-table-column prop="no" label="序号" width="50" align="center">
          </el-table-column>
          <el-table-column prop="question" label="问题" width="350">
          </el-table-column>
          <el-table-column prop="answer" label="答案"> </el-table-column>
        </el-table>
        <span slot="footer" class="dialog-footer" style="float:right;margin-top:30px;">
         <el-button @click="dialogwenjuan = false">取 消</el-button>
         <el-button @click="saveDialogwenjuan" type="primary" v-if="showbtn">保存</el-button>
       </span>
      </div>
    </el-dialog>

    <el-dialog
      title="问卷历史数据"
      :visible.sync="dialoghistory"
      width="70%"
      :close-on-click-modal="false"
    >
      <div style="min-height: 500px; padding: 0 20px 20px 20px">
        <el-table
          :data="tableData1"
          stripe
          border
          style="width: 100%"
          max-height="650"
        >
          <el-table-column prop="creTime" label="时间" >
          </el-table-column>
          <el-table-column label="操作" align="center">
        <template slot-scope="scope">
          <el-button type="text"  @click="detailIndex(scope.row,1)" >详情</el-button>
        </template>
      </el-table-column>
        </el-table>
      </div>
    </el-dialog>
  </section>
</template>

<script>
import chat from "./chat.vue";
import ltop from "./ltop.vue";
import rtop from "./rtop.vue";
import lbottom from "./lbottom.vue";
import rbottom from "./rbottom.vue";
export default {
  name: "",
  components: {
    chat,
    ltop,
    lbottom,
    rtop,
    rbottom,
  },
  data() {
    return {
      theme: "home",
      value1: "",
      dialogwenjuan: false,
      tableData: [],
      tableData1:[],
      dialoghistory:false,
      showbtn:true
    };
  },
  mounted() {
    this.getAllData();

    window.addEventListener("resize", this.resizeHandleChart);
  },
  destroyed() {
    /* 窗口变化时自适应 步骤三 组件被注销时，缩放函数是匿名函数，且仍然在事件监听列表中，
    因此匿名函数和匿名函数中用到的外部变量在组件注销后均不会被清理。
     所以要手动清理 */
    window.removeEventListener("resize", this.resizeHandleChart);
    this.getchatmsg();
  },
  methods: {
    resizeHandleChart() {
      this.$refs.ltop.resize();
      this.$refs.rtop.resize();
      this.$refs.lbottom.resize();
      this.$refs.rbottom.resize();
    },
    getchatmsg() {
      this.$http
        // .get("http://172.16.17.34:8080/mqtt/cancel")
        .get("http://127.0.0.1:8080/mqtt/cancel")
        .then((res) => {});
    },
    getAllData() {
      this.getData();
      this.getLtop();
      this.getlBottom();
      this.getRbottom();
    },
    saveDialogwenjuan(){
      this.$http
        // .post("http://172.16.23.208:8080/room109/savePittsburghRes",{dataList:this.tableData})
        .post("http://124.222.15.162:8080/room109/savePittsburghRes",{dataList:this.tableData})
        .then((res) => {
          this.$message.success("保存成功");
          this.dialogwenjuan = false
        });
    },
    detailIndex(item,index){
      
      this.$http
        // .get(`http://172.16.23.208:8080/room109/pittsburgh/detail?chatId=${item.chatId}`)
        .get(`http://124.222.15.162:8080/room109/pittsburgh/detail?chatId=${item.chatId}`)
        .then((res) => {
          if(index){
            this.showbtn = false
          }
          this.tableData = res.data.data
          this.dialogwenjuan = true
        });
    },
    getCurrentDate(item) {
      const date = new Date(item);
      const year = date.getFullYear();
      const month = date.getMonth() + 1; // JavaScript的月份是从0开始的，所以需要加1
      const day = date.getDate();
      const hours = date.getHours().toString().padStart(2, '0'); // 补零
      const minutes = date.getMinutes().toString().padStart(2, '0'); // 补零          
      const second = date.getSeconds().toString().padStart(2, '0');
      return `${year}-${month}-${day} ${hours}:${minutes}:${second}`;
    },
    getData() {
      // var yesterday = this.getDay(-1);
      // this.value1 = yesterday
      // this.$http
      //   .get(`http://124.222.15.162:8080/historydetails?date=${this.value1}`)
      //   .then((res) => {
      //     if(res.data.code==200){
      //       this.$refs.rtop.setData(res.data.data)
      //     }else{
      //       this.$message.error('该日期无睡眠数据');
      //     }
      //   });
      let obj = {
        deepCount: 100,
        lightCount: 70,
        remCount: 60,
        helfWakeCount: 80,
      };
      this.$refs.rtop.setData(obj);
    },
    getRandomInt(min, max) {
      min = Math.ceil(min);
      max = Math.floor(max);
      return Math.floor(Math.random() * (max - min + 1)) + min;
    },
    gitHistory(){
      this.$http
        // .get(`http://172.16.23.208:8080/room109/pittsburgh/list?userId=q`)
        .get(`http://124.222.15.162:8080/room109/pittsburgh/list?userId=q`)
        .then((res) => {
          this.tableData1 = res.data.data
          this.tableData1.forEach(item=>{
            item.creTime = this.getCurrentDate(item.creTime)
            // console.log(this.getCurrentDate(item.creTime))
          })
          this.dialoghistory = true
        });
    },
    getLtop() {
      // this.$http
      //   .get(`http://124.222.15.162:8080/snorecount`)
      //   .then((res) => {
      //     console.log(res.data.data)
      //     let newArr = res.data.data.reverse()
      //     this.$refs.ltop.setData(newArr)
      //   });
      var arr = [];
      for (let index = 0; index < 13; index++) {
        const num1 = this.getRandomInt(100, 300);
        const num2 = this.getRandomInt(0, 2);
        arr.push({ snoreCount: num1, awakenCount: num2 });
      }
      this.$refs.ltop.setData(arr);
    },
    emitDialogopen(){
      console.log('结束对话')
      this.getAnswer()
      this.showbtn = true
      this.dialogwenjuan = true;
    },
    getAnswer(){
      this.$http
        // .get(`http://172.16.23.208:8080/mqtt/getPittsburghRes`)
        .get(`http://127.0.0.1:8080/mqtt/getPittsburghRes`)
        .then((res) => {
          this.tableData = res.data.data
        });
    },
    getlBottom() {
      // this.$http
      //   .get(`http://124.222.15.162:8080/sleepeff`)
      //   .then((res) => {
      //     let newArr = res.data.data.reverse()
      //     this.$refs.lbottom.setData(newArr)
      //   });
      var arr = [];
      for (let index = 0; index < 13; index++) {
        const num1 = this.getRandomInt(70, 90);
        arr.push({ sleepEff: num1 });
      }
      this.$refs.lbottom.setData(arr);
    },
    getRbottom() {
      // this.$http
      //   .get(`http://124.222.15.162:8080/getpittsburghdata`)
      //   .then((res) => {
      //     let newArr = res.data.data.reverse()
      //     this.$refs.rbottom.setData(newArr)
      //   });
      var arr = [];
      for (let index = 0; index < 13; index++) {
        const num1 = this.getRandomInt(5, 9);
        arr.push({ pittsburgh: num1, data: num1 });
      }
      this.$refs.rbottom.setData(arr);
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
    jumpSleep() {
      this.$router.push("/Insomniatherapy");
    },
    search() {
      this.$refs.centerC.link();
    },
  },
};
</script>

<style lang="scss" scoped>
.sleeptherapy {
  width: 100%;
  height: 100%;
  background: #010f28;
  .head {
    width: 100%;
    height: 143px;
    background: url("~@/assets/home/head.png") no-repeat;
    display: flex;
    background-size: cover;
    justify-content: center;
    align-items: center;
    font-size: 50px;
    padding-bottom: 50px;
    font-weight: 700;
    .title2 {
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
  .containerBtm {
    width: 100%;
    height: calc(100vh - 143px);
    display: flex;
    .leftcontainer {
      width: 32%;
      height: 100%;
      padding: 20px 20px 20px 40px;
      .topDiv {
        width: 100%;
        height: 47%;
        border: 1px solid #14376b;
        border-radius: 4px;
        background: rgba(36, 41, 75, 0.5);
      }
      .btmDiv {
        width: 100%;
        height: 47%;
        border: 1px solid #14376b;
        border-radius: 4px;
        background: rgba(36, 41, 75, 0.5);
        margin-top: 5%;
      }
    }
    .centercontainer {
      width: 36%;
      height: 100%;
      padding: 20px;
      .centerDiv {
        width: 100%;
        height: 97.7%;
        border: 1px solid #14376b;
        border-radius: 4px;
        background: rgba(36, 41, 75, 0.5);
      }
    }
    .rightcontainer {
      width: 32%;
      height: 100%;
      padding: 20px 40px 20px 20px;
      .topDivR {
        width: 100%;
        height: 47%;
        border: 1px solid #14376b;
        border-radius: 4px;
        background: rgba(36, 41, 75, 0.5);
      }
      .btmDivR {
        width: 100%;
        height: 47%;
        border: 1px solid #14376b;
        border-radius: 4px;
        background: rgba(36, 41, 75, 0.5);
        margin-top: 5%;
      }
    }
  }
  .titleCommon {
    width: 100%;
    height: 80px;
    line-height: 80px;
    color: #fff;
    font-family: "思源黑体" !important;
    font-size: 1.6em;
    padding-left: 20px;
    position: relative;
    display: flex;
    align-items: center;
    margin-top: -10px;
  }
  .btmDivL {
    width: 100%;
    height: calc(100% - 80px);
  }
}
</style>
<style>
@media screen and (min-width: 2500px) {
  .sleeptherapy {
    zoom: 1.5;
  }
}
</style>

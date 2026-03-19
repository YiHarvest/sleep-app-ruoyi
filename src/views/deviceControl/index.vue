<template>
  <section class="containerC">
    <div style="width: 10%; height: 100%">
      <el-menu
        default-active="2"
        class="el-menu-vertical-demo"
        background-color="#545c64"
        text-color="#fff"
        active-text-color="#ffd04b"
        style="height: 100%"
        @select = 'selectMenu'
      >
        <el-menu-item index="2" >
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
    <div style="height: 100%; width: 90%;padding:20px 20px 0 20px">
      <div style="width: 100%; height: 40px; margin-bottom: 20px;display: flex;" >
        <el-select v-model="valuetest" placeholder="请选择">
          <el-option
            v-for="item in options"
            :key="item.value"
            :label="item.label"
            :value="item.value">
          </el-option>
        </el-select>
        <el-input v-model="query.name" style="width:250px;margin-left:20px;" placeholder="请输入查询条件" clearable ></el-input>
        <el-button type="primary" @click="getDevice" style="margin-left:20px;">查询</el-button>
        <el-button type="primary" @click="plopen">批量开启</el-button>
        <el-button style="margin-left: 20px" @click="plclose"
          >批量关闭</el-button
        >
        <el-button type="success" style="margin-left: 20px" @click="plshezhi"
          >批量设置参数</el-button
        >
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
        <el-table-column type="selection" width="55" align="center">
        </el-table-column>
        <el-table-column label="产品图片" width="140" align="center">
          <template slot-scope="scope">
            <img
              :src="'https://images.tuyacn.com/' + scope.row.icon"
              style="max-height: 35px"
            />
          </template>
        </el-table-column>
        <el-table-column
          prop="name"
          label="产品名称"
          width="240"
          align="center"
        >
        </el-table-column>
        <el-table-column label="联网状态" width="140" align="center">
          <template slot-scope="scope">
            <div
              style="
                width: 100%;
                height: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
              "
            >
              <div class="circle" :class="{ gray: !scope.row.online }"></div>
            </div>
          </template>
        </el-table-column>
        <el-table-column label="开关" width="140" align="center">
          <template slot-scope="scope">
            <div
              style="
                width: 100%;
                height: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
              "
            >
              <div class="circle" :class="{ gray: !scope.row.isOpen }"></div>
            </div>
          </template>
        </el-table-column>
        <el-table-column label="LED" width="140" align="center">
          <template slot-scope="scope">
            <div
              style="
                width: 100%;
                height: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
              "
            >
              <div class="circle" :class="{ gray: !scope.row.isLed }"></div>
            </div>
          </template>
        </el-table-column>
        <el-table-column label="操作" align="center">
          <template slot-scope="scope">
            <el-button type="text" @click="detail(scope.row.uuid,scope.row,scope.row.id)"
              >查看详情</el-button
            >
          </template>
        </el-table-column>
      </el-table>
    </div>
    <el-dialog :title="'设备详情:' + productName" :visible.sync="dialogVisible" width="90%" :close-on-click-modal="false">
      <el-tabs type="border-card" v-model="activeName">
        <el-tab-pane label="设备参数" name="first">
          <el-row style="display:flex;justify-content: center;align-items: center;">
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>灯板温度1：</div>
                  <div style="float: right;margin-right:30px">{{deviceInfo.ra_temp2/10}}℃</div>
                </div>
              </el-card>
            </el-col>
            <el-col :span="1" style="border:1px solid transparent"></el-col>
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>灯板温度2：</div>
                  <div style="float: right;margin-right:30px">{{deviceInfo.ra_temp1/10}}℃</div>
                </div>
              </el-card>
            </el-col>
          </el-row>

          <el-row style="display:flex;justify-content: center;align-items: center;margin-top:20px">
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>灯板温度3：</div>
                  <div style="float: right;margin-right:30px">{{deviceInfo.ra_temp3/10}}℃</div>
                </div>
              </el-card>
            </el-col>
            <el-col :span="1" style="border:1px solid transparent"></el-col>
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>模块温度:</div>
                  <div style="float: right;margin-right:30px">{{deviceInfo.env_temp/10}}℃</div>
                </div>
              </el-card>
            </el-col>
          </el-row>

          <el-row style="display:flex;justify-content: center;align-items: center;margin-top:20px">
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>线路板温度:</div>
                  <div style="float: right;margin-right:30px">{{deviceInfo.chip_temp}}℃</div>
                </div>
              </el-card>
            </el-col>
            <el-col :span="1" style="border:1px solid transparent"></el-col>
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>湿度:</div>
                  <div style="float: right;margin-right:30px">{{deviceInfo.shidu/10}}%</div>
                </div>
              </el-card>
            </el-col>
          </el-row>
          <el-row style="display:flex;justify-content: center;align-items: center;margin-top:20px">
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>总电流：</div>
                  <div style="float: right;margin-right:30px">{{(deviceInfo.dianliu1+deviceInfo.dianliu2+deviceInfo.dianliu3+deviceInfo.fsdl)/1000}}A</div>
                </div>
              </el-card>
            </el-col>
            <el-col :span="1" style="border:1px solid transparent"></el-col>
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>总功率:</div>
                  <div style="float: right;margin-right:30px">{{ Number(((deviceInfo.dianliu1+deviceInfo.dianliu2+deviceInfo.dianliu3+deviceInfo.fsdl)/1000*25/0.9).toFixed(2)) }}W</div>
                </div>
              </el-card>
            </el-col>
          </el-row>
          <el-row style="display:flex;justify-content: center;align-items: center;margin-top:20px">
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>灯板电流1:</div>
                  <div style="float: right;margin-right:30px">{{deviceInfo.dianliu1/1000}}A</div>
                </div>
              </el-card>
            </el-col>

            <el-col :span="1" style="border:1px solid transparent"></el-col>
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>灯板电流2:</div>
                  <div style="float: right;margin-right:30px">{{deviceInfo.dianliu2/1000}}A</div>
                </div>
              </el-card>
            </el-col>
   
          </el-row>
          <el-row style="display:flex;justify-content: center;align-items: center;margin-top:20px">
    
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>灯板电流3:</div>
                  <div style="float: right;margin-right:30px">{{deviceInfo.dianliu3/1000}}A</div>
                </div>
              </el-card>
            </el-col>
            <el-col :span="1" style="border:1px solid transparent"></el-col>
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>风扇电流:</div>
                  <div style="float: right;margin-right:30px">{{deviceInfo.fsdl/1000}}A</div>
                </div>
              </el-card>
            </el-col>

          </el-row>
          <el-row style="display:flex;justify-content: center;align-items: center;margin-top:20px">
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>温度1传感器:</div>
                  <div style="float: right;margin-right:30px" v-if="deviceInfo.ntc1 =='0'">正常</div>
                  <div style="float: right;margin-right:30px;color:red" v-else>故障</div>
                </div>
              </el-card>
            </el-col>
            <el-col :span="1" style="border:1px solid transparent"></el-col>
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>温度2传感器:</div>
                  <div style="float: right;margin-right:30px" v-if="deviceInfo.ntc2 =='0'">正常</div>
                  <div style="float: right;margin-right:30px;color:red" v-else>故障</div>
                </div>
              </el-card>
            </el-col>
          </el-row>
          <el-row style="display:flex;justify-content: center;align-items: center;margin-top:20px">
            <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>温度3传感器:</div>
                  <div style="float: right;margin-right:30px" v-if="deviceInfo.ntc3 =='0'">正常</div>
                  <div style="float: right;margin-right:30px;color:red" v-else>故障</div>
                </div>
              </el-card>
            </el-col>
            <el-col :span="1" style="border:1px solid transparent"></el-col>
            <!-- <el-col :span="11"> -->
              <el-col :span="11">
              <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>版本号:</div>
                  <div style="float: right;margin-right:30px">{{deviceInfo.version/10}}</div>
                </div>
              </el-card>
            </el-col>
              <!-- <el-card>
                <div style="display: flex; align-items: center;justify-content: space-between;font-size:18px">
                  <div>温度2传感器:</div>
                  <div style="float: right;margin-right:30px">{{deviceInfo.version/10}}</div>
                </div> -->
              </el-card>
            </el-col>
          </el-row>
        </el-tab-pane>
        <el-tab-pane label="设备工作记录" name="second">
          <div class="block">
              <span class="demonstration">请选择日期区间查询:</span>
              <el-date-picker
                v-model="value2"
                type="daterange"
                align="right"
                unlink-panels
                range-separator="至"
                start-placeholder="开始日期"
                end-placeholder="结束日期"
                :picker-options="pickerOptions"
                style="margin-left:20px;"
                @change="changeData">
              </el-date-picker>
              <el-button type="primary" style="margin-left:20px" @click="exportExcel">导出</el-button>
            </div>
            <echarts ref="echarts"></echarts>
            <echarts2 ref="echarts2"></echarts2>
            <echarts4 ref="echarts4"></echarts4>
            <echarts1 ref="echarts1"></echarts1>
            <echarts3 ref="echarts3"></echarts3>

        </el-tab-pane>
      </el-tabs>
    </el-dialog>
    <el-dialog
      title="批量设置参数"
      :visible.sync="dialogVisible1"
      width="90%"
      :close-on-click-modal="false"
      >
      <canshu @cancel="cancel" ref="canshu" @close="close"></canshu>
    </el-dialog>
  
  </section>
</template>

<script>
import { getDevices, batchSwitch, getDeviceDtl,listTestReport } from "@/api/login";
import echarts from './echarts.vue'
import echarts1 from './echarts1.vue'
import echarts2 from './echarts2.vue'
import echarts3 from './echarts3.vue'
import echarts4 from './echarts4.vue'
import canshu from './canshu.vue'
export default {
  name: "",
  props: {},
  data() {
    return {
      tableData: [],
      dialogVisible: false,
      deviceInfo: {
          ra_temp1: '',
          ra_temp2: '',
          ra_temp3: '',
          env_temp: '',
          chip_temp:'',
          shidu:'',
          current: '',
          dianliu1:'',
          dianliu2:'',
          dianliu3:'',
          zongdianliu:'',
          fsdl:'',
          version:'',
          ntc1:'',
          ntc2:'',
          ntc3:'',
      },
      activeName:'first',
      dialogVisible1:false,
      valuetest:'test',
      options:[
         {
          value: 'test',
          label: '测试库'
        }, {
          value: 'prod',
          label: '正式'
        }
      ],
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
          // disabledDate(time) {
          //   return time.getTime() > Date.now() - 8.64e7;
          // }
        },
        value2: '',
        currentId:'',
        userName:'',
        productName:'',
        query:{
          name:''
        },
    

    };
  },
  components:{
    echarts,
    echarts1,
    echarts2,
    canshu,
    echarts3,
    echarts4
  },
  methods: {
    getDevice() {
       if(this.query.name){

        this.$http
          .get(`http://124.222.15.162:8080/autotest/getDevicesList2?query=${this.query.name}&env=${this.valuetest}`)
          .then((res) => {
            
              // let arr = res.data.data
              // this.tableData = arr
              this.tableData = res.data.data.list
          });
     
       }else{
        this.$http
          .get(`http://124.222.15.162:8080/autotest/getDevicesList2?env=${this.valuetest}`)
          .then((res) => {
             this.tableData = res.data.data.list
            // let arr = []
            //   res.data.data.forEach(item=>{
            //       item.list.forEach(v=>{
            //         arr.push(v)
            //       })
            //   })
            //   this.tableData = arr
           

          });
       }

    },
    cancel(){
      this.dialogVisible1 = false
    },
    selectMenu(index){
      if(index==2){
         this.$router.push('/deviceControl')
      }else if(index==3){
        this.$router.push('/equipmentWarning')
      }else if(index==4){
        this.$router.push('/sleepMonitoring')
      }
    },
    plopen() {
      let xz = this.$refs.multipleTable.selection.map((item) => item.id);
      if (xz.length == 0) {
        return this.$message.error("请选择设备进行操作");
      }
      batchSwitch({ deviceIds: xz, isOpen: true })
        .then((res) => {
          this.$message.success("开启成功");
          setTimeout(()=>{
            this.getDevice();

          },1500)
        })
        .catch((err) => {
          this.$message.error("开启失败");
        });
    },
    plclose() {
      let xz = this.$refs.multipleTable.selection.map((item) => item.id);
      if (xz.length == 0) {
        return this.$message.error("请选择设备进行操作");
      }
      batchSwitch({ deviceIds: xz, isOpen: false })
        .then((res) => {
          this.$message.success("关闭成功");
           setTimeout(()=>{
            this.getDevice();

          },1500)
        })
        .catch((err) => {
          this.$message.error("关闭失败");
        });
    },
    exportExcel(){
      if(!this.value2){
        return this.$message.error("请选择导出日期");
      }
      var date = new Date(this.value2[0]);
      var date1 = new Date(this.value2[1]);

      var start = date.getTime()
      var end = date1.getTime() + 86400000
      listTestReport({startTime:start,endTime:end,uuid:this.currentId, exportFlag:true}).then(res=>{
          window.open( `http://124.222.15.162:8080/common/download?fileName=${res.msg}&delete=false`)
      })
    },
    close(){
      this.dialogVisible1 =false
    },
    plshezhi() {
      let xz = this.$refs.multipleTable.selection.map((item) => item.id);
      if (xz.length == 0) {
        return this.$message.error("请选择设备进行操作");
      }
      this.dialogVisible1 = true
      this.$nextTick(()=>{
        this.$refs.canshu.reset()
        this.$refs.canshu.setIds(xz)
      })
    },
    detail(id,data,id2) {
      this.productName = data.name
      getDeviceDtl(id2).then((res) => {
        res.forEach(item=>{
          if(item.code=='pir_nobody_decide_time'){
            this.deviceInfo.ra_temp1 = item.value
          }else if(item.code=='today_runtime_2'){
            this.deviceInfo.ra_temp2 = item.value
          }else if(item.code=='pir_somebody_decide_time'){
            this.deviceInfo.ra_temp3 = item.value
          }else if(item.code=='uvc_temp'){
            this.deviceInfo.env_temp = item.value
          }else if(item.code=='chip_temp'){
            this.deviceInfo.chip_temp = item.value/10
          }else if(item.code=='shidu_mode'){
            this.deviceInfo.shidu = item.value
          }else if(item.code=='today_runtime'){
            this.deviceInfo.current = item.value
          }else if(item.code=='delay_on_time_left'){
            this.deviceInfo.dianliu1 = item.value
          }else if(item.code=='custom_time_set_2'){
            this.deviceInfo.dianliu2 = item.value
          }else if(item.code=='disinfect_left_2'){
            this.deviceInfo.dianliu3 = item.value
          }else if(item.code=='hard_ver'){
            this.deviceInfo.zongdianliu = item.value
          }else if(item.code=='fast_time_set_2'){
            this.deviceInfo.fsdl = item.value
          }else if(item.code=='total_runtime'){
            this.deviceInfo.version = item.value
          }else if(item.code=='NTC1'){
            this.deviceInfo.ntc1 = item.value
          }else if(item.code=='NTC2'){
            this.deviceInfo.ntc2 = item.value
          }else if(item.code=='NTC3'){
            this.deviceInfo.ntc3 = item.value
          }
        })
        console.log(this.deviceInfo)
        // this.deviceInfo = {
        //   ra_temp1: res[28].value,
        //   ra_temp2: res[26].value,
        //   ra_temp3: res[27].value,
        //   env_temp: res[36].value,
        //   chip_temp:res[37].value/10,
        //   shidu:res[39].value,
        //   current: res[25].value,
        //   dianliu1:res[3].value,
        //   dianliu2:res[11].value,
        //   dianliu3:res[12].value,
        //   zongdianliu:res[35].value,
        //   fsdl:res[15].value,
        //   version:res[5].value,
        //   ntc1:res[40].value,
        //   ntc2:res[41].value,
        //   ntc3:res[42].value,
        // };
      });
      this.currentId = id
      this.reset()
      this.dialogVisible = true;
    },
    reset(){
      this.activeName = 'first'
      this.value2 = ''
      this.$nextTick(()=>{
        this.$refs.echarts.clean()
        this.$refs.echarts1.clean()
        this.$refs.echarts2.clean()
        this.$refs.echarts3.clean()
        this.$refs.echarts4.clean()

      })

    },
    changeData(){
      var date = new Date(this.value2[0]);
      var date1 = new Date(this.value2[1]);
      var start = date.getTime()
      var end = date1.getTime() + 86400000
      listTestReport({startTime:start,endTime:end,uuid:this.currentId}).then(res=>{
          this.echartsData = res.data
          var _this = this
          var time = this.echartsData.map(item=>{return _this.timefilter(+item.time)})
          var raTemp1 = this.echartsData.map(item=>{return item.raTemp1})
          var raTemp2 = this.echartsData.map(item=>{return item.raTemp2})
          var raTemp3 = this.echartsData.map(item=>{return item.raTemp3})
          var ray1 = this.echartsData.map(item=>{return item.ray1})
          var devSwitch = this.echartsData.map(item=>{ 
            if(item.devSwitch=='true'){
                 return 1
            }else{
              return 0
            }
          })
          var ray1 = this.echartsData.map(item=>{ 
            if(item.ray1=='true'){
                 return 1
            }else{
              return 0
            }
          })
          var raTemp4 = this.echartsData.map(item=>{ 
            if(item.ray2){
                 return item.ray2
            }else{
              return 0
            }
          })
          var current = this.echartsData.map(item=>{return item.current})
          var dl1 = this.echartsData.map(item=>{return item.pm10})
          var dl2 = this.echartsData.map(item=>{return item.pm25})
          var dl3 = this.echartsData.map(item=>{return item.co2})
          var fsdl = this.echartsData.map(item=>{return item.cho2})
          var zgl = current.map(item=>{return Number((item*25/0.9).toFixed(2))})
          this.$refs.echarts.setChart(time,raTemp1,raTemp2,raTemp3,ray1,current,raTemp4)
          this.$refs.echarts1.setChart(time,devSwitch)
          this.$refs.echarts3.setChart(time,ray1)
          this.$refs.echarts4.setChart(time,zgl)
          this.$refs.echarts2.setChart(time,raTemp1,raTemp2,raTemp3,ray1,current,dl1,dl2,dl3,fsdl)
      })
    },
      timefilter(time) {
        var date = new Date(time);
        var YY = date.getFullYear() + '-';
        var MM = (date.getMonth() + 1 < 10 ? '0' + (date.getMonth() + 1) : date.getMonth() + 1) + '-';
        var DD = (date.getDate() < 10 ? '0' + (date.getDate()) : date.getDate());
        var hh = (date.getHours() < 10 ? '0' + date.getHours() : date.getHours()) + ':';
        var mm = (date.getMinutes() < 10 ? '0' + date.getMinutes() : date.getMinutes()) ;
        var ss = (date.getSeconds() < 10 ? '0' + date.getSeconds() : date.getSeconds());
        return  MM + DD + ' ' + hh + mm 
    },
  },
  mounted() {
    console.log(sessionStorage.getItem('sessionObj'))
    if(sessionStorage.getItem('sessionObj')){
      let user = JSON.parse(sessionStorage.getItem('sessionObj'))
      if(user.data){
        let aa = JSON.parse(user.data)
        this.userName = aa.username
      }
    }
    this.getDevice();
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

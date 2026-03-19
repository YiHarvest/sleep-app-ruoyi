<template>
  <section class="containerC">
    <div style="width: 10%; height: 100%">
      <el-menu
        default-active="3"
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
      <el-input v-model="query.deviceName" style="width:250px;" placeholder="请输入设备名称" clearable ></el-input>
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
      </el-date-picker>
        <el-button type="primary" @click="getDevice" style="margin-left:20px;">查询</el-button>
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
        <el-table-column  prop="deviceName" label="设备名称" width="200" align="center">
        </el-table-column>
        <el-table-column  prop="uuid" label="uuid" width="200" align="center">
        </el-table-column>
        <el-table-column
          prop="logName"
          label="告警原因"
          align="center"
        >
        </el-table-column>
        <el-table-column label="告警时间" align="center">
          <template slot-scope="scope">
             {{scope.row.createTime.replace('T','  ')}}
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
  </section>
</template>

<script>
import { deviceList } from "@/api/login";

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
    };
  },
  components: {},
  methods: {
    getDevice() {
      var query = this.removePropertyofnull(this.query)
      console.log(this.value2)
        deviceList({...query,...this.page}).then((res) => {
          this.tableData = res.data.records
          this.page.total = res.data.total
        });


    },
    removePropertyofnull(obj){
      Object.keys(obj).forEach(item=>{
        if(!obj[item])  delete obj[item]
      })
      return obj;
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
    console.log(sessionStorage.getItem("sessionObj"));
    if (sessionStorage.getItem("sessionObj")) {
      let user = JSON.parse(sessionStorage.getItem("sessionObj"));
      if (user.data) {
        let aa = JSON.parse(user.data);
        this.userName = aa.username;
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

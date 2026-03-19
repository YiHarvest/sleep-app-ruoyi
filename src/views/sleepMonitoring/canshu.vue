<template>
  <section class="containerA">
    <el-button type="primary" style="margin-bottom: 20px" @click="addNew">新增</el-button>
    <el-radio-group v-model="radio" style="margin-left:440px;">
      <el-radio :label="1">每天</el-radio>
      <el-radio :label="2">每个工作日</el-radio>
    </el-radio-group>
    <el-table :data="tableData" style="width: 100%" border>
      <el-table-column label="工作模式" width="300" align="center">
        <template slot-scope="scope">
          <el-radio-group v-model="scope.row.workMode" @change="changeMode(scope.row)">
            <el-radio :label="1">连续工作模式</el-radio>
            <!-- <el-radio :label="2">脉冲模式</el-radio> -->
          </el-radio-group>
        </template>
      </el-table-column>
      <el-table-column label="起始时间-结束时间" align="center">
        <template slot-scope="scope">
          <el-time-picker
            is-range
            v-model="scope.row.value"
            range-separator="到"
            format="HH:mm:ss"
            value-format="HH:mm:ss"
            start-placeholder="开始时间"
            end-placeholder="结束时间"
            placeholder="选择时间范围">
          </el-time-picker>
        </template>  
      </el-table-column>
      <!-- <el-table-column label="脉冲时间" align="center">
        <template slot-scope="scope">
          <el-input-number v-model="scope.row.workTime"  :min="0" :disabled="scope.row.workMode==1" ></el-input-number>
        </template>
      </el-table-column>
      <el-table-column label="周期" align="center">
        <template slot-scope="scope">
          <el-input-number v-model="scope.row.period"  :min="0" :disabled="scope.row.workMode==1" ></el-input-number>
        </template>
      </el-table-column> -->
      <el-table-column label="操作" align="center" width="100">
        <template slot-scope="scope">
          <el-button type="text"  @click="deleteData(scope.$index)" v-if="scope.$index!=0">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <span  style="position: absolute;right:0;bottom:0">
      <el-button @click="cancel">取 消</el-button>
      <el-button type="primary" @click="Savemode">确 定</el-button>
  </span>
  </section>
</template>

<script>
export default {
  name: "",
  data() {
    return {
      tableData: [{workMode:1}],
      radio:1,
      ids:''
    };
  },
  methods: {
    changeMode() {},
    addNew(){
      if(!this.tableData[this.tableData.length-1].value){
        return this.$message.error("请先选择上一条起始时间与结束时间");
      }
      this.tableData.push({workMode:1})
    },
    changeMode(row){
      row.workTime = null
      row.period = null
    },
    setIds(ids){
     this.ids = ids
    },
    deleteData(index){
     this.tableData.splice(index,1)
    },
    Savemode(){
      if(!this.tableData[this.tableData.length-1].value){
        return this.$message.error("请先选择最后一条数据的起始截止时间");
      }
      let arr = this.tableData.map(item=>{return item.value})
      let newTime = arr.flat()
      newTime = newTime.map(item=>{return Date.parse(item)})
      if(!this.isIncreasing(newTime)){
        return this.$message.error("后一条设置起始时间不能小于前一条结束时间");
      }
      let arr1 = []
      this.tableData.forEach(item=>{
        arr1.push({startTime:item.value[0],endTime:item.value[1],work:item.workMode})
      })
      let obj = {
        deviceIds:this.ids,
        workMode:this.radio,
        timePeriods:arr1
      }
      console.log(obj)
        this.$http
        .post("http://124.222.15.162:8080/autotest/addAutoJob",obj)
        .then((res) => {
           this.$message.success('批量修改成功')
           this.$emit('close')
        });
    },
    cancel(){
      this.$emit('cancel')
    },
    reset(){
     this.tableData =[{workMode:1}]
    },
    isIncreasing(arr) {  
      if (arr.length < 2) {  
        return true;  
      }  
      for (let i = 1; i < arr.length; i++) {  
        if (arr[i] <= arr[i - 1]) {  
          return false;  
        }  
      }  
      return true;  
    }
  },
  mounted() {},
};
</script>

<style lang="scss" scoped>
.containerA {
  width: 100%;
  height: 500px;
  position: relative;
}
</style>

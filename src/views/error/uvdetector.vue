<template>
   <!-- <v-scale-screen :fullScreen="true"> -->
    <div class="chat-box">
      <el-table
        :data="tableData"
        border
        style="width: 100%">
        <el-table-column
          prop="date"
          label="设备名称"
          width="180">
        </el-table-column>
        <el-table-column
          prop="name"
          label="电池电量状态"
          width="180">
        </el-table-column>
        <el-table-column
          prop="address"
          label="电池状态">
        </el-table-column>
      </el-table>
      <div style="width:100%;height:80px;display: flex;justify-content: center;align-items: center;">
        <el-pagination
          background
          layout="prev, pager, next"
          :total="1000">
        </el-pagination>
      </div>

     </div>
   <!-- </v-scale-screen> -->
</template>

<script>

export default {
  data() {
    return {
      tableData: [{
          date: '2016-05-02',
          name: '王小虎',
          address: '上海市普陀区金沙江路 1518 弄'
        }, {
          date: '2016-05-04',
          name: '王小虎',
          address: '上海市普陀区金沙江路 1517 弄'
        }, {
          date: '2016-05-01',
          name: '王小虎',
          address: '上海市普陀区金沙江路 1519 弄'
        }, {
          date: '2016-05-03',
          name: '王小虎',
          address: '上海市普陀区金沙江路 1516 弄'
        }]
    };
  },
  methods: {
    openwenjuan(){
       this.$refs.chat.openwenjuan()
    }
  },
  components: {
   
  },
};
</script>

<style lang="scss" scoped>
.chat-box {
  width: 100%;
  height: 100%;
  padding: 65px 1% 1% 2%;
  position: relative;
  background: #fff;
}
</style>

<template>
  <div class="barChart"></div>
</template>

<script>
import * as echarts from "echarts";
export default {
  name: "",
  data() {
    return {
      
    };
  },
  methods: {
    setChart(time, raTemp1, raTemp2, raTemp3, ray1, current,dl1,dl2,dl3,fsdl) {
      var time = time
      if (window.innerWidth > 2560) {
        var fontSize = 40;
        var fontSize1 = 26;
        var fontSize2 = 20;
      } else {
        var fontSize = 31;
        var fontSize1 = 18;
        var fontSize2 = 15;
      }
      let option = {
        title: {
          text: '电流',
          left: 'center',//title 组件离容器左侧的距离.'left', 'center', 'right'
          top:'top', //title 组件离容器上侧的距离.'top', 'middle', 'bottom'
          textStyle:{
            color:"#000",
            fontSize:"20",
          }
        },
        legend: {
        data: ['总电流','灯板电流1','灯板电流2','灯板电流3','风扇电流'],      //图例名称
        right: 100,                              //调整图例位置
        top: 0,                                  //调整图例位置
        itemHeight: 15,                      //修改icon图形大小                    //图例前面的图标形状
        textStyle: {                            //图例文字的样式
            color: '#000',               //图例文字颜色
            fontSize: 17                //图例文字大小
        }
      },
        xAxis: {
          data: time
        },
        yAxis: {
          type: 'value',
          axisLabel: {
              formatter: '{value}A'   // 这里将单位设为百分比（%）
          }
        },
        series: [
          {
            data:current,
            type: 'line',
            name:'总电流'
          },{
            data:dl1,
            type: 'line',
            name:'灯板电流1'
          },{
            data:dl2,
            type: 'line',
            name:'灯板电流2'
          },{
            data:dl3,
            type: 'line',
            name:'灯板电流3'
          },{
            data:fsdl,
            type: 'line',
            name:'风扇电流'
          },
        ],
        tooltip:{
          trigger:'axis'
        }
      };
     
      this.myChart = this.$echarts(this.$el);

      this.myChart.clear();
      this.myChart.resize();
      this.myChart.setOption(option);
    },
    resize() {
      this.myChart.resize();
    },
    clean(){
      if(this.myChart){
        this.myChart.clear();
      }
    },
    getNearly7Day() {
      let days = [];
      var date = new Date();
      for (let i = 0; i <= 24 * 13; i += 24) {
        //今天加上前6天
        let dateItem = new Date(date.getTime() - i * 60 * 60 * 1000); //使用当天时间戳减去以前的时间毫秒（小时*分*秒*毫秒）
        let y = dateItem.getFullYear(); //获取年份
        let m = dateItem.getMonth() + 1; //获取月份js月份从0开始，需要+1
        let d = dateItem.getDate(); //获取日期
        m = this.addDate0(m); //给为单数的月份补零
        d = this.addDate0(d); //给为单数的日期补零
        let valueItem = m + "/" + d; //组合
        days.push(valueItem); //添加至数组
      }
      return days.reverse();
    },
    //给日期加0
    addDate0(time) {
      if (time.toString().length == 1) {
        time = "0" + time.toString();
      }
      return time;
    },
    setData(arr) {
      this.setChart(arr);
    },
  },
  mounted() {
    // this.setChart();
  },
};
</script>

<style lang="scss" scoped>
.barChart {
  width: 100%;
  height: 200px;
}
.barChart2 {
  width: 100%;
  height: 200px;
  margin-top:20px
}
.barChart3 {
  width: 100%;
  height: 200px;
  margin-top:20px
}
</style>

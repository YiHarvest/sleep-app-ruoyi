<template>
  <div class="barChart1"></div>
</template>

<script>
import echarts from "echarts";
export default {
  name: "",
  data() {
    return {
      echartData: [25, 20, 5, 4, 30, 34, 36],
    };
  },
  methods: {
    setChart() {
      let option ={
          backgroundColor: "transparent",
          color: ["#37A2DA", "#32C5E9", "#67E0E3"],
          title:{
              text: '室内紫外线强度',
              x: 'center',
              y: 'center',
              textStyle: {
                  color: '#fff',
                  fontSize: 14,
                  fontWeight: '100',
              }
          },
          series: [{
              name: '',
              type: 'gauge',
              "startAngle": 180, //总的360，设置180就是半圆
              "endAngle": 0,
              "radius": 110,
              "center": ["50%", "77%"], //整体的位置设置
              min: 0,                 // 最小的数据值,默认 0 。映射到 minAngle。
              max: 100,               // 最大的数据值,默认 100 。映射到 maxAngle。
              splitNumber: 10,  
              axisLabel: {
                    show: false,
                },
                detail: {
                  show: false,
              },
              axisLine: {
                  show: true,
                  lineStyle: {
                      width: 30,
                      shadowBlur: 0,
                      color: [
                          [0.3, 'green'],
                          [0.7, 'yellow'],
                          [1, '#fd666d']
                      ]
                  }
              },
              data: [{
                  value: 50,
                  name: '',
              }]

          }]
      };
      this.myChart = this.$echarts(this.$el);

      this.myChart.clear();
      this.myChart.resize();
      this.myChart.setOption(option);
    },
    getNearly7Day() {
      let days = [];
      var date = new Date();
      for (let i = 0; i <= 24 * 6; i += 24) {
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
  },
  mounted() {
    this.setChart();
  },
};
</script>

<style lang="scss" scoped>
.barChart1 {
  width: 150%;
  height: 90%;
  margin-left:-20%;
}
</style>

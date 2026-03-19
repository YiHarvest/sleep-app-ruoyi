<template>
  <div class="barChart"></div>
</template>

<script>
import * as echarts from "echarts";
export default {
  name: "",
  data() {
    return {
      echartData: [88, 90, 89, 91, 87, 93, 90],
    };
  },
  methods: {
    setChart(arr) {
      let option = {
          tooltip: {
            trigger: 'item'
          },
          legend: {
            bottom: '10%',
            left: 'center',
            textStyle:{
              fontSize:24
            }
          },
          series: [
            {
              name: '睡眠时长',
              type: 'pie',
              radius: ['0%', '60%'],
              center:['50%','35%'],
              avoidLabelOverlap: false,
              label: {
                show: true,
                textStyle:{
                  fontSize:24
                }
              },
              labelLine: {
                show: true
              },
              data: [
                { value: 1048, name: '深睡眠' },
                { value: 735, name: '浅睡眠' },
                { value: 580, name: '清醒' },
                { value: 484, name: 'REM睡眠' }
              ],
              emphasis: {
                itemStyle: {
                  shadowBlur: 10,
                  shadowOffsetX: 0,
                  shadowColor: 'rgba(0, 0, 0, 0.5)'
                }
              }
            }
          ]
        };
      console.log(option);
      this.myChart = this.$echarts(this.$el);

      this.myChart.clear();
      this.myChart.resize();
      this.myChart.setOption(option);
    },
    resize() {
      this.myChart.resize();
    },
    getNearly7Day() {
            let days = []
            var date = new Date()
            for (let i = 0; i <= 24 * 13; i += 24) {
                //今天加上前6天
                let dateItem = new Date(date.getTime() - i * 60 * 60 * 1000) //使用当天时间戳减去以前的时间毫秒（小时*分*秒*毫秒）
                let y = dateItem.getFullYear() //获取年份
                let m = dateItem.getMonth() + 1 //获取月份js月份从0开始，需要+1
                let d = dateItem.getDate() //获取日期
                m = this.addDate0(m) //给为单数的月份补零
                d = this.addDate0(d) //给为单数的日期补零
                let valueItem = m + '/' + d //组合
                days.push(valueItem) //添加至数组
            }
            return days.reverse()
        },
          //给日期加0
          addDate0(time) {
            if (time.toString().length == 1) {
                time = '0' + time.toString()
            }
            return time
        },
        setData(arr){
          this.setChart(arr)
        }
  },
  mounted() {
    this.setChart();
  },
};
</script>

<style lang="scss" scoped>
.barChart {
  width: 100%;
  height: 100%;
}
</style>

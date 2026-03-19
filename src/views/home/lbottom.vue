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
      var time = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14];
      var bar = arr.map((item)=>{return item.sleepEff})
      let option = {
        backgroundColor: "transparent",
        tooltip: {
          trigger: "axis",
          axisPointer: {
            type: "shadow",
          },
        },
        grid: {
          top: "15%",
          right: "8%",
          left: "10%",
          bottom: "14%",
        },
        xAxis: [
          {
            type: "category",
            data: this.getNearly7Day(),
            axisLine: {
              lineStyle: {
                color: "rgba(255,255,255,.5)",
              },
            },
            axisLine: {
              show: false,
            },
            axisLabel: {
              margin: 10,
              color: "#fff",
              textStyle: {
                fontSize: 14,
              },
            },
          },
        ],
        yAxis: [
          {
            axisLabel: {
              formatter: "{value}",
              color: "#fff",
            },
            show: true,  //   前提：  y轴肯定是要显示的
            name: "（%）",  //  你的单位写在这就可以
            nameTextStyle: {   //  单位样式
                color: "#FFFFFF",    //  字体颜色
                fontSize: 17, 	//  字体大小
                padding: [10,35,4,0]		//  内填充
            },
            axisLine: {
              show: false,
            },
            splitLine: {
              lineStyle: {
                color: "rgba(255,255,255,0.12)",
              },
            },
          },
        ],
        series: [
          {
            type: "bar",
            data: bar,
            barWidth: "10px",
            itemStyle: {
              normal: {
                color: new echarts.graphic.LinearGradient(
                  0,
                  1,
                  0,
                  0,
                  [
                    {
                      offset: 0,
                      color: "#FE654A", // 0% 处的颜色
                    },
                    {
                      offset: 1,
                      color: "#FABF2C", // 100% 处的颜色
                    },
                  ],
                ),
                barBorderRadius: [30, 30, 0, 0]
              },
            },
          },
        ],
      };
      console.log(option);
      this.myChart = this.$echarts(this.$el);

      this.myChart.clear();
      this.myChart.resize();
      this.myChart.setOption(option);
    },
    resize() {
      this.myChart.resize();
    }, getNearly7Day() {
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
    // this.setChart();
  },
};
</script>

<style lang="scss" scoped>
.barChart {
  width: 100%;
  height: 100%;
}
</style>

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
      var sportTime = arr.map((item)=>{return item.snoreCount})
      var sportData = arr.map((item)=>{return item.awakenCount})
      // var sportTime = [354, 345, 351, 335, 300, 310, 300,288,285,270,260,250,244,260];
      // var sportData = [4,4,3,2,3,2,3,2,3,2,2,2,1,1];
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
        // backgroundColor: '#2C313E',
        legend: [
        {
          show: true,
          orient: "vertical",
          left: "0%",
          top: "0%",
          itemWidth: 20,
          itemHeight: 10,
          textStyle: {
            color: "#fff",
            fontSize: fontSize1,
          },
          itemGap: 60,
          data:['打鼾次数'],
          x:'left'
        },
        {
          show: true,
          orient: "vertical",
          right: "0%",
          top: "0%",
          itemWidth: 20,
          itemHeight: 10,
          textStyle: {
            color: "#fff",
            fontSize: fontSize1,
          },
          itemGap: 60,
          data:['夜间觉醒次数'],
          x:'right'
        },
        ],
          // icon: "rect",
          // top: 0,
          // left: "center",
          // itemWidth: 20,
          // itemHeight: 15,
          // itemGap: 60,
          // textStyle: {
          //   color: "#fff",
          // },
        tooltip: {
          trigger: "axis",
        },
        grid: {
          top: "18%",
          left: "3%",
          right: "4%",
          bottom: "8%",
          containLabel: true,
        },
        xAxis: [
          {
            type: "category",
            data: this.getNearly7Day(),
            axisLine: {
              show: true,
              lineStyle: {
                // 使用深浅的间隔色
                color: '#3F6E93'
            }

            },
            axisLabel: {
              textStyle: {
                color: "#fff",
              },
              
            },
            boundaryGap: false,
            axisTick: {
              //坐标轴刻度相关设置。
              show: false,
            },
          },
        ],
        yAxis: [
          {
            type: "value",
            show: true,  //   前提：  y轴肯定是要显示的
            // name: "次数",  //  你的单位写在这就可以
            // nameTextStyle: {   //  单位样式
            //     color: "#FFFFFF",    //  字体颜色
            //     fontSize: 17, 	//  字体大小
            //     padding: [10,30,4,0]		//  内填充
            // },
            
            axisTick: {
              show: false,
            },
            axisLine: {
              show: false,
            },
            axisLabel: {
              textStyle: {
                color: "#fff", //左侧数标
              },
            },
            splitLine: {
              show: true,
              lineStyle: {
                color: "#2D3550",
                type: "solid",
                opacity: 1,
              },
            },
          },
          {
            type: "value",
            position: "right",
            axisTick: {
              show: false,
            },
            axisLabel: {
              textStyle: {
                color: "#fff", //右侧数标
              },
              formatter: "{value}",
            },
            axisLine: {
              show: false,
            },
            splitLine: {
              show: false,
            },
          },
        ],
        series: [
          {
            name: "打鼾次数",
            type: "bar",
            data: sportTime,
            symbolSize: 1,
            barWidth: "9px",
            symbol: "circle",
            smooth: true,
            yAxisIndex: 0,
            showSymbol: false,
            lineStyle: {
              width: 1,
              color: "#00CA94", //绿线颜色
            },
            itemStyle: {
              normal: {
                color: "#FD843F", //绿线渐变颜色
                areaStyle: {
                  color: new echarts.graphic.LinearGradient(0, 1, 0, 0, [
                    {
                      offset: 0,
                      color: "#FD843F",
                    },
                    {
                      offset: 1,
                      color: "#FD843F",
                    },
                  ]),
                },
              },
            },
          },
          {
            name: "夜间觉醒次数",
            type: "bar",
            data: sportData,
            symbolSize: 1,
            barWidth: "9px",
            yAxisIndex: 1,
            symbol: "circle",
            smooth: true,
            showSymbol: false,
            lineStyle: {
              width: 1,
              color: "#1E9FFF", //黄线颜色
            },
            itemStyle: {
              normal: {
                color: "rgba(30, 1159, 255, 1)",
                areaStyle: {
                  color: new echarts.graphic.LinearGradient(0, 1, 0, 0, [
                    {
                      offset: 0,
                      color: "rgba(30, 1159, 255, 0)",
                    },
                    {
                      offset: 1,
                      color: "rgba(30, 1159, 255, 1)",
                    },
                  ]),
                },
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

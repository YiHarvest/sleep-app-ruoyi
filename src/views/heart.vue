<template>
  <div class="barChart"></div>
</template>

<script>
import * as echarts from "echarts";
export default {
  name: "",
  data() {
    return {};
  },
  methods: {
    setChart(arr) {
      let breath = arr.map((item) => item.avgHeart);
      let heart =  arr.map((item) => item.avgBreath);
      let time =   arr.map((item) => item.time);
      let option = {
        backgroundColor: "transparent",
        grid: {
          top: "25%",
          right: "6%",
          left: "8%",
          bottom: "14%",
        },
        tooltip: {
          trigger: "axis",
          axisPointer: {
            type: "shadow",
            label: {
              show: false,
            },
          },
        },
        legend: {
          icon:'rect',
          data: ["呼吸",'心率'],
          top: "10%",
          textStyle: {
            color: "#ffffff",
          },
        },
        xAxis: {
          data: time,
          axisLine: {
            show: true, //隐藏X轴轴线
            lineStyle: {
              color: "#fff",
            },
          },
          axisTick: {
            show: false, //隐藏X轴刻度
          },
          axisLabel: {
            show: true,
            textStyle: {
              color: "#fff", //X轴文字颜色
            },
          },
        },
        yAxis: [
          {
            type: "value",
            yAxisIndex: 0,
            show: true,  //   前提：  y轴肯定是要显示的
            name: "呼吸（次/分）",  //  你的单位写在这就可以
            nameTextStyle: {   //  单位样式
                color: "#FFFFFF",    //  字体颜色
                fontSize: 15, 	//  字体大小
                padding: [20,-10,20,0]		//  内填充
            },
            min:0,
            max:30,
            splitLine: {
              show: false,
            },
            axisTick: {
              show: false,
            },
            axisLine: {
              show: false,
              lineStyle: {
                color: "#FFFFFF",
              },
            },
            axisLabel: {
              show: true,
              textStyle: {
                color: "#fff",
              },
            },
          },
          {
            type: "value",
            yAxisIndex: 1,
            min:0,
            max:100,
            show: true,  //   前提：  y轴肯定是要显示的
            name: "心率（次/分）",  //  你的单位写在这就可以
            nameTextStyle: {   //  单位样式
                color: "#FFFFFF",    //  字体颜色
                fontSize: 15, 	//  字体大小
                padding: [20,-10,20,0]		//  内填充
            },
            splitLine: {
              show: false,
            },
            axisTick: {
              show: false,
            },
            axisLine: {
              show: false,
              lineStyle: {
                color: "#FFFFFF",
              },
            },
            axisLabel: {
              show: true,
              textStyle: {
                color: "#fff",
              },
            },
          },
        ],
        series: [
          {
            name: "呼吸",
            type: "line",
            yAxisIndex: 0, //使用的 y 轴的 index，在单个图表实例中存在多个 y轴的时候有用
            smooth: true, //平滑曲线显示
            showAllSymbol: true, //显示所有图形。
            symbol: "circle", //标记的图形为实心圆
            symbolSize: 1, //标记的大小
            itemStyle: {
              //折线拐点标志的样式
              color: "#1E9EFD",
            },
            lineStyle: {
              color: "#1E9EFD",
            },
            data: breath
          },
          {
            name: "心率",
            type: "line",
            yAxisIndex: 1, //使用的 y 轴的 index，在单个图表实例中存在多个 y轴的时候有用
            smooth: true, //平滑曲线显示
            showAllSymbol: true, //显示所有图形。
            symbol: "circle", //标记的图形为实心圆
            symbolSize: 1, //标记的大小
            itemStyle: {
              //折线拐点标志的样式
              color: "#DDB82E",
            },
            lineStyle: {
              color: "#DDB82E",
            },
            data: heart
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
      //合并两个数组
    },
    setData(arr){
          this.setChart(arr)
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
  },
  mounted() {
    //  this.setData()
  },
};
</script>

<style lang="scss" scoped>
.barChart {
  width: 650px;
  height: 380px;
}
</style>

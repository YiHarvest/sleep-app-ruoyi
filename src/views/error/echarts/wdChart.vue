<template>
  <div class="barChart"></div>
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
    setChart(data, data1) {
      let newdata = data.map((item) => {
        return +item.value;
      });
      let devTime = data.map((item) => {
        return item.devTime + ":00";
      });
      let data2 = data1.map((item) => {
        return +item.value;
      });
      const max1 = Math.max.apply(null, newdata);
      const max2 = Math.max.apply(null, data2);
      // console.log(newdata)
      let option = {
        tooltip: {
          trigger: "axis",
          axisPointer: {
            // 坐标轴指示器，坐标轴触发有效
            type: "shadow", // 默认为直线，可选为：'line' | 'shadow'
          },
          backgroundColor: "#11367a",
          textStyle: {
            color: "#fff",
            fontSize: 14,
          },
        },
        legend: {
          data: ["温度", "湿度"],
          right: "13%",
          itemGap:330,
          top: "0%",
          textStyle: {
            color: "#ffffff",
          },
          icon: 'rect',
        },
        grid: {
          top: "12%",
          bottom: "10%",
          left: "10%",
          right: "10%",
          containLabel: false,
        },
        xAxis: [
          {
            type: "category",
            boundaryGap: true,
            axisLine: {
              symbol: ["none", "arrow"],
              symbolSize: [6, 6],
              symbolOffset: [0, 10],
              lineStyle: {
                color: "#1484BF",
              },
            },
            axisTick: { show: false },
            axisLabel: {
              color: "#fff",
              fontSize: 14,
              interval: 0,
            },
            data: devTime,
            name: "时间",
            nameGap: -5,
            nameTextStyle: {
              color: "#fff",
              fontSize: 16,
              align: "right",
              padding: [24, -50, 0, 0],
            },
          },
        ],
        yAxis: [
          {
            type: "value",
            scale: true,
            min: 0,
            max:max1*2,
            axisLine: {
              symbol: ["none", "arrow"],
              symbolSize: [6, 6],
              lineStyle: {
                color: "#1484BF",
              },
            },
            axisLabel: {
              color: "#fff",
              showMaxLabel: false,
              fontSize: 14,
            },
            splitLine: {
              show: false,
            },
            name: "(℃)",
            nameGap: -5,
            nameTextStyle: {
              color: "#fff",
              fontSize: 16,
              align: "right",
              padding: [40, 10, 13, 0],
            },
          },
          {
            type: "value",
            scale: true,
            max: 100,
            min:20,
            axisLine: {
              symbol: ["none", "arrow"],
              symbolSize: [6, 6],
              lineStyle: {
                color: "#1484BF",
              },
            },
            axisLabel: {
              color: "#fff",
              showMaxLabel: false,
              fontSize: 14,
            },
            splitLine: {
              show: false,
            },
            name: "(%)",
            nameGap: -5,
            nameTextStyle: {
              color: "#fff",
              fontSize: 16,
              align: "right",
              padding: [0, 0, 10, 0],
            },
          },
        ],
        series: [
          {
            name: "温度",
            type: "line",
            symbol: "emptyCircle",
            smooth: true,
            yAxisIndex: 0,
            itemStyle: {
              color: "#00E5F2",
              borderColor: "#00E5F2",
              borderWidth: 2,
            },
            // areaStyle: {
            //   // 区域填充样式
            //   normal: {
            //     // 线性渐变，前4个参数分别是x0,y0,x2,y2(范围0~1);相当于图形包围盒中的百分比。如果最后一个参数是‘true’，则该四个值是绝对像素位置。
            //     color: new echarts.graphic.LinearGradient(
            //       0,
            //       0,
            //       0,
            //       1,
            //       [
            //         { offset: 0, color: "#00E5F2" },
            //         { offset: 1, color: "#00E5F2" },
            //       ],
            //       false
            //     ),
            //     // shadowColor: "rgba(53,142,215, 0.9)", // 阴影颜色
            //     // shadowBlur: 20 // shadowBlur设图形阴影的模糊大小。配合shadowColor,shadowOffsetX/Y, 设置图形的阴影效果。
            //   },
            // },
            data: newdata,
          },
          {
            name: "湿度",
            type: "line",
            symbol: "emptyCircle",
            smooth: true,
            yAxisIndex: 1,
            itemStyle: {
              color: "#5568DA",
              borderColor: "#5568DA",
              borderWidth: 2,
            },
            // areaStyle: {
            //   // 区域填充样式
            //   normal: {
            //     // 线性渐变，前4个参数分别是x0,y0,x2,y2(范围0~1);相当于图形包围盒中的百分比。如果最后一个参数是‘true’，则该四个值是绝对像素位置。
            //     color: new echarts.graphic.LinearGradient(
            //       0,
            //       0,
            //       0,
            //       1,
            //       [
            //         { offset: 0, color: "#00E5F2" },
            //         { offset: 1, color: "#00E5F2" },
            //       ],
            //       false
            //     ),
            //     // shadowColor: "rgba(53,142,215, 0.9)", // 阴影颜色
            //     // shadowBlur: 20 // shadowBlur设图形阴影的模糊大小。配合shadowColor,shadowOffsetX/Y, 设置图形的阴影效果。
            //   },
            // },
            data: data2,
          },
        ],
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
    // this.setChart();
  },
};
</script>

<style lang="scss" scoped>
.barChart {
  width: 100%;
  height: 90%;
}
</style>

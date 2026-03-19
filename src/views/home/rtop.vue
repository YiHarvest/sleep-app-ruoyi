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
    setChart(data1) {
      const backgroundColor = 'transparent'
      const tooltip = {
        show: true,
        formatter: '{b}:{d}%',
      }
      const cols = ['#3BDBDB', '#6CEBEB', '#C2FFFF', '#FFFFFF']
      const color = ['#04cab7', ...cols]
      let option = {
        backgroundColor,
        color,
        //tooltip,
        series: [
          {
            name: "",
            type: "pie",
            center: ["50%", "50%"], //圆心的位置
            top: "1%", //单单指的饼图距离上面的距离，top越大饼图越小
            left: "0%", //单单指的饼图距离左面的距离，会改变饼图的大小
            radius: ["0%", "100%"], //环形图的本质就在这里 [内半径!=0，外半径] 外半径越大，圆越大
            avoidLabelOverlap: false, //做同心圆用到
            clockwise: false, //顺时针排列
            startAngle: 160, //起始角度 影响不大
            roseType: "area", //area|radius

            label: {
              show: true,
              formatter: '{b|{b}}\n{hr|}\n{d|{d}%}',
              normal: {
                show: true,
                rich: {
                  b: {
                    fontSize: 12,
                    fontFamily: "PingFang SC",
                    fontWeight: 300,
                    color: "#fff",
                    padding: 0,
                    lineHeight: 25,
                    textAlign: "center",
                  },
                  hr: {
                    borderColor: cols[1],
                    width: "100%",
                    borderWidth: 1,
                    height: 0,
                  },
                  d: {
                    fontSize: 16,
                    fontFamily: "Source Han Sans CN",
                    color: cols[0],
                    fontWeight: 400,
                    lineHeight: 25,
                    align: "center",
                  },
                },
              },
            },
            labelLine: {
              normal: {
                length: 2,
                length2: 0,
                lineStyle: {
                  color: cols[2],
                },
              },
            },

            itemStyle: {
              //每个扇形的设置
              borderColor: "rgba(0,0,0,.1)", //扇形边框颜色
              borderWidth: 0, //扇形边框大小 要先给borderColor颜色 设置borderWidth才会有效果
            },
            data:data1.sort((a, b) => b.value - a.value), //数组从大到小排序

            emphasis: {
              scale: true,
              scaleSize: 10,

              //启用鼠标放上去放大效果，这个挺好的
              itemStyle: {
                shadowOffsetX: 0,
                shadowColor: "rgba(0, 0, 0, 0.5)",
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
    setData(data) {
      let arr = []
      arr.push({value:data.deepCount,name:'深睡眠时间'},{value:data.helfWakeCount,name:'半清醒时间'},{value:data.lightCount,name:'浅睡眠时间'},{value:data.remCount,name:'做梦时间'})
      this.setChart(arr);
    },
    resize() {
      this.myChart.resize();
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

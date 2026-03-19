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
    setChart(data) {
      if(data){
        var deepSleep = data.deepSleep 
        var sleepWeak = data.sleepWeak
        var lightSleep = data.lightSleep
        var sleepRem = data.sleepRem
      }else{
        var deepSleep = 0
        var sleepWeak = 0
        var lightSleep = 0
        var sleepRem = 0
      }

       let  option = {
            tooltip: {
                trigger: 'item'
            },
            legend: {
                orient: 'vertical',
                left: 'left'
            },
            series: [
                {
                    name: '睡眠分布',
                    type: 'pie',
                    radius: '70%',
                    data: [
                        {value: deepSleep, name: '深睡眠时间'},
                        {value: sleepWeak, name: '清醒时间'},
                        {value: lightSleep, name: '浅睡眠时间'},
                        {value: sleepRem, name: '做梦时间'},
                    ],
                    emphasis: {
                        itemStyle: {
                            shadowBlur: 10,
                            shadowOffsetX: 0,
                            shadowColor: 'rgba(0, 0, 0, 0.5)'
                        }
                    },
                    itemStyle: {
                      normal: {
                        color: function(params) {
                            // 预定义一个颜色数组
                            var colorList = [
                                '#EE6666','#91CC75','#FAC858','#5470C6'
                            ];
                            // 返回每个饼图扇区的颜色
                            return colorList[params.dataIndex % colorList.length];
                        }
                      }
                    }
                    },

            ]
        };
     
      this.myChart = this.$echarts(this.$el);

      this.myChart.clear();
      this.myChart.resize();
      this.myChart.setOption(option);
    },
    clean(){
      if(this.myChart){
        this.myChart.clear();
      }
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
  height: 400px;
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

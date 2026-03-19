<template>
    <div class="barChart"></div>
</template>

<script>
export default {
    name: '',
    data() {
        return {
            echartData:[10, 11, 12,10, 11, 12, 12,10,11,13,10,9]
        }
    },
    methods: {
        setChart(data) {
            let morningCount =  data.map((item)=>{return item.morningCount})
            let afternoonCount =  data.map((item)=>{return item.afternoonCount})
            
            let option = {
                tooltip: {
                    trigger: 'axis',
                    axisPointer: {            // 坐标轴指示器，坐标轴触发有效
                        type: 'shadow'        // 默认为直线，可选为：'line' | 'shadow'
                    },
                    backgroundColor: '#11367a',
                    textStyle: {
                        color: '#fff',
                        fontSize: 14,
                    },
                },
                legend: {
                    data: ['上午', '下午'],
                    left: "11%",
                    top: "0%",
                    itemWidth: 20,
                    itemHeight: 15,
                    textStyle: {
                        color: '#ffffff',
                    }
                },
                grid: {
                    top: '12%',
                    bottom: '10%',
                    left: "10%",
                    right: '10%',
                    containLabel: false
                },
                xAxis: [
                    {
                        type: 'category',
                        boundaryGap: true,
                        axisLine: {
                            symbol: ['none', 'arrow'],
                            symbolSize: [6, 6],
                            symbolOffset: [0, 10],
                            lineStyle: {
                                color: '#1484BF'
                            }
                        },
                        axisTick: {show: false},
                        axisLabel: {
                            color: '#fff',
                            fontSize: 14,
                            interval: 0,
                        },
                        data: this.getNearly7Day(),
                        name: '日期',
                        nameGap: -5,
                        nameTextStyle: {
                            color: '#fff',
                            fontSize: 16,
                            align: 'right',
                            padding: [10, -60, 0, 0]
                        },
                    }
                ],
                yAxis: [
                    {
                        type: 'value',
                        scale: true,              
                        axisLine: {
                            symbol: ['none', 'arrow'],
                            symbolSize: [6, 6],
                            lineStyle: {
                                color: '#1484BF'
                            }
                        },
                        axisLabel: {
                            color: '#fff',
                            showMaxLabel: false,
                            fontSize: 14
                        },
                        splitLine: {
                            show: false,
                        },
                        name: '(分钟)',
                        nameGap: -5,
                        nameTextStyle: {
                            color: '#fff',
                            fontSize: 16,
                            align: 'right',
                            padding: [20, 10, 0, 0]
                        },
                    }
                ],
                series: [
                    {
                        name: '上午',
                        type: 'bar',
                        itemStyle: {
                            normal:{
                                    
                                    color:{
                                        type: 'linear',
                                        x: 0,
                                        y: 0,
                                        x2: 0,
                                        y2: 1,
                                        colorStops: [{
                                            offset: 0, color: '#66DED0' // 0% 处的颜色
                                        },
                                            {
                                                offset: 0.4, color: '#43BDE8' // 40% 处的颜色
                                            }, {
                                                offset: 1, color: '#239EFD' // 100% 处的颜色
                                            }],
                                        global: false // 缺省为 false
                                    } //背景渐变色
                            },
                        },
                        barWidth: 20,
                        barCategoryGap: 10,
                        data:morningCount,
                       
                    },
                    {
                        name: '下午',
                        type: 'bar',
                        itemStyle: {
                            normal:{
                                    
                                    color:{
                                        type: 'linear',
                                        x: 0,
                                        y: 0,
                                        x2: 0,
                                        y2: 1,
                                        colorStops: [{
                                            offset: 0, color: '#0DE2D0' // 0% 处的颜色
                                        },
                                            {
                                                offset: 0.4, color: '#25D4E8' // 40% 处的颜色
                                            }, {
                                                offset: 1, color: '#412EFD' // 100% 处的颜色
                                            }],
                                        global: false // 缺省为 false
                                    } //背景渐变色
                            },
                        },
                        barWidth: 20,
                        barCategoryGap: 10,
                        data:afternoonCount,
                       
                    },
                ]
            };
            this.myChart = this.$echarts(this.$el);

            this.myChart.clear();
            this.myChart.resize()
            this.myChart.setOption(option);
        },
        getNearly7Day() {
            let days = []
            var date = new Date()
            for (let i = 0; i <= 24 * 6; i += 24) {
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
        // this.setChart()
    },
}
</script>

<style lang="scss" scoped>
.barChart {
    width: 100%;
    height: 90%;
}
</style>
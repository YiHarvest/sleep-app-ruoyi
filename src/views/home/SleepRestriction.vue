<template>
  <section class="sleep-restriction-container">
    <div class="restriction-header">
      <h3>睡眠限制</h3>
      <p class="subtitle">通过限制床上时间，提高睡眠效率，养成固定的睡眠习惯</p>
    </div>
    
    <div class="sleep-schedule">
      <div class="schedule-card">
        <div class="time-block">
          <div class="time-label">
            <img src="~@/assets/bedroom/xiaojin.jpg" alt="睡眠图标" class="time-icon">
            <span>睡觉时间</span>
          </div>
          <div class="time-value" @click="openTimePicker('bedtime')">
            {{ formatTime(bedtime) }}
          </div>
          <div class="time-description">点击设置您的睡觉时间</div>
        </div>
        
        <div class="time-block">
          <div class="time-label">
            <img src="~@/assets/bedroom/xiaobai.jpg" alt="起床图标" class="time-icon">
            <span>起床时间</span>
          </div>
          <div class="time-value" @click="openTimePicker('wakeup')">
            {{ formatTime(wakeup) }}
          </div>
          <div class="time-description">点击设置您的起床时间</div>
        </div>
      </div>
      
      <div class="schedule-info">
        <div class="info-item">
          <div class="info-label">睡眠时长</div>
          <div class="info-value">{{ sleepDuration }}</div>
        </div>
        <div class="info-item">
          <div class="info-label">睡前准备时间</div>
          <div class="info-value">{{ bedtimePreparation }}</div>
        </div>
        <div class="info-item">
          <div class="info-label">本周平均睡眠效率</div>
          <div class="info-value">{{ weeklyEfficiency }}%</div>
        </div>
      </div>
    </div>
    
    <div class="efficiency-chart">
      <h4>本周睡眠效率统计</h4>
      <div class="chart-container" ref="chartContainer"></div>
    </div>
    
    <!-- 时钟选择器弹窗 -->
    <el-dialog
      :title="timePickerTitle"
      :visible.sync="timePickerVisible"
      width="300px"
      custom-class="time-picker-dialog"
      :show-close="false"
      center
    >
      <div class="clock-container">
        <div class="clock">
          <div class="clock-face">
            <div class="clock-center"></div>
            <div 
              v-for="hour in 12" 
              :key="'hour-'+hour"
              class="hour-mark"
              :style="getHourMarkStyle(hour)"
            >
              <span class="hour-number">{{ hour }}</span>
            </div>
            <div 
              class="clock-hand hour" 
              :style="getHourHandStyle()"
            ></div>
            <div 
              class="clock-hand minute" 
              :style="getMinuteHandStyle()"
            ></div>
          </div>
        </div>
        
        <div class="time-display">
          <el-time-select
            v-model="selectedTime"
            :picker-options="{
              start: '00:00',
              step: '00:15',
              end: '23:45'
            }"
            placeholder="选择时间"
          >
          </el-time-select>
        </div>
      </div>
      
      <div class="dialog-footer">
        <el-button @click="timePickerVisible = false">取消</el-button>
        <el-button type="primary" @click="confirmTimeSelection">确定</el-button>
      </div>
      
      <div v-if="timePickerType === 'bedtime' && showBedtimeRecommendation" class="recommendation-text">
        您预定的睡眠时间为 {{ formatTime(selectedTime) }}，建议您在 {{ formatTime(getBedtimePreparation()) }} 上床。
      </div>
      
      <div v-if="timePickerType === 'wakeup' && showWakeupRecommendation" class="recommendation-text">
        您预定的起床时间为 {{ formatTime(selectedTime) }}，建议您清醒后15分钟内离开床。
      </div>
    </el-dialog>
  </section>
</template>

<script>
import * as echarts from 'echarts'

export default {
  name: 'SleepRestriction',
  data() {
    return {
      bedtime: '22:30',
      wakeup: '07:00',
      timePickerVisible: false,
      timePickerType: 'bedtime', // 'bedtime' 或 'wakeup'
      timePickerTitle: '选择时间',
      selectedTime: '',
      showBedtimeRecommendation: false,
      showWakeupRecommendation: false,
      weeklyEfficiencyData: [85, 88, 92, 87, 89, 91, 86], // 模拟数据：周一到周日
      chart: null
    }
  },
  computed: {
    sleepDuration() {
      const bedtimeParts = this.bedtime.split(':').map(Number)
      const wakeupParts = this.wakeup.split(':').map(Number)
      
      let bedtimeMinutes = bedtimeParts[0] * 60 + bedtimeParts[1]
      let wakeupMinutes = wakeupParts[0] * 60 + wakeupParts[1]
      
      // 处理跨天情况
      if (wakeupMinutes < bedtimeMinutes) {
        wakeupMinutes += 24 * 60
      }
      
      const durationMinutes = wakeupMinutes - bedtimeMinutes
      const hours = Math.floor(durationMinutes / 60)
      const minutes = durationMinutes % 60
      
      return `${hours}小时${minutes > 0 ? minutes + '分钟' : ''}`
    },
    bedtimePreparation() {
      // 根据本周平均睡眠效率确定睡前可在床时间
      const efficiency = this.weeklyEfficiency
      let preparationTime = 20 // 默认20分钟
      
      if (efficiency > 90) {
        preparationTime = 20
      } else if (efficiency >= 85 && efficiency <= 90) {
        preparationTime = 15
      } else {
        preparationTime = 10
      }
      
      return `${preparationTime}分钟`
    },
    weeklyEfficiency() {
      // 计算平均睡眠效率
      const sum = this.weeklyEfficiencyData.reduce((acc, val) => acc + val, 0)
      return Math.round(sum / this.weeklyEfficiencyData.length)
    }
  },
  mounted() {
    this.initChart()
    window.addEventListener('resize', this.resizeChart)
  },
  beforeDestroy() {
    window.removeEventListener('resize', this.resizeChart)
    if (this.chart) {
      this.chart.dispose()
    }
  },
  methods: {
    openTimePicker(type) {
      this.timePickerType = type
      this.timePickerTitle = type === 'bedtime' ? '选择睡觉时间' : '选择起床时间'
      this.selectedTime = type === 'bedtime' ? this.bedtime : this.wakeup
      this.showBedtimeRecommendation = false
      this.showWakeupRecommendation = false
      this.timePickerVisible = true
    },
    confirmTimeSelection() {
      if (this.timePickerType === 'bedtime') {
        this.bedtime = this.selectedTime
        this.showBedtimeRecommendation = true
      } else {
        this.wakeup = this.selectedTime
        this.showWakeupRecommendation = true
      }
      
      // 不立即关闭弹窗，让用户看到建议文本
      setTimeout(() => {
        if (!this.showBedtimeRecommendation && !this.showWakeupRecommendation) {
          this.timePickerVisible = false
        }
      }, 3000)
    },
    getBedtimePreparation() {
      // 计算建议上床时间（睡觉时间前20分钟）
      const timeParts = this.selectedTime.split(':').map(Number)
      let totalMinutes = timeParts[0] * 60 + timeParts[1] - 20
      
      // 处理跨天情况
      if (totalMinutes < 0) {
        totalMinutes += 24 * 60
      }
      
      const hours = Math.floor(totalMinutes / 60)
      const minutes = totalMinutes % 60
      
      return `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}`
    },
    formatTime(timeString) {
      if (!timeString) return ''
      return timeString
    },
    getHourMarkStyle(hour) {
      const angle = (hour * 30) - 90 // 每小时30度，从12点开始（-90度）
      const radians = angle * Math.PI / 180
      const markRadius = 42 // 时钟刻度半径百分比
      
      // 计算刻度位置
      const x = 50 + markRadius * Math.cos(radians)
      const y = 50 + markRadius * Math.sin(radians)
      
      return {
        left: `${x}%`,
        top: `${y}%`,
        transform: `translate(-50%, -50%) rotate(${angle}deg)`
      }
    },
    getHourHandStyle() {
      if (!this.selectedTime) return {}
      
      const timeParts = this.selectedTime.split(':').map(Number)
      const hours = timeParts[0] % 12
      const minutes = timeParts[1]
      
      // 时针角度：每小时30度 + 分钟贡献的角度
      const angle = (hours * 30) + (minutes * 0.5) - 90
      
      return {
        transform: `translateX(-50%) rotate(${angle}deg)`
      }
    },
    getMinuteHandStyle() {
      if (!this.selectedTime) return {}
      
      const timeParts = this.selectedTime.split(':').map(Number)
      const minutes = timeParts[1]
      
      // 分针角度：每分钟6度
      const angle = (minutes * 6) - 90
      
      return {
        transform: `translateX(-50%) rotate(${angle}deg)`
      }
    },
    initChart() {
      this.$nextTick(() => {
        if (this.$refs.chartContainer) {
          this.chart = echarts.init(this.$refs.chartContainer)
          
          const option = {
            tooltip: {
              trigger: 'axis',
              formatter: '{b}: {c}%',
              axisPointer: {
                type: 'shadow'
              }
            },
            grid: {
              left: '3%',
              right: '4%',
              bottom: '3%',
              containLabel: true
            },
            xAxis: {
              type: 'category',
              data: ['周一', '周二', '周三', '周四', '周五', '周六', '周日'],
              axisLine: {
                lineStyle: {
                  color: '#8E929E'
                }
              },
              axisLabel: {
                color: '#ddd'
              }
            },
            yAxis: {
              type: 'value',
              name: '睡眠效率(%)',
              nameTextStyle: {
                color: '#8E929E'
              },
              min: 70,
              max: 100,
              axisLine: {
                lineStyle: {
                  color: '#8E929E'
                }
              },
              axisLabel: {
                color: '#ddd'
              },
              splitLine: {
                lineStyle: {
                  color: 'rgba(255, 255, 255, 0.1)'
                }
              }
            },
            series: [{
              name: '睡眠效率',
              type: 'bar',
              data: this.weeklyEfficiencyData,
              itemStyle: {
                color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                  { offset: 0, color: '#4dabf7' },
                  { offset: 1, color: '#1890ff' }
                ])
              },
              barWidth: '40%',
              label: {
                show: true,
                position: 'top',
                formatter: '{c}%',
                color: '#fff'
              }
            }]
          }
          
          this.chart.setOption(option)
        }
      })
    },
    resizeChart() {
      if (this.chart) {
        this.chart.resize()
      }
    }
  }
}
</script>

<style lang="scss" scoped>
.sleep-restriction-container {
  display: flex;
  flex-direction: column;
  height: 100%;
  background-color: #010f28;
  border: 1px solid #133365;
  border-radius: 4px;
  color: #fff;
  overflow-y: auto;
  padding: 20px;
  
  .restriction-header {
    text-align: center;
    margin-bottom: 20px;
    
    h3 {
      margin: 0 0 10px;
      font-size: 1.8em;
      background-image: -webkit-linear-gradient(
        bottom,
        #f9fafe,
        #becbf4,
        #96acec
      );
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    
    .subtitle {
      color: #8E929E;
      font-size: 1.1em;
      margin: 0;
    }
  }
  
  .sleep-schedule {
    display: flex;
    flex-direction: column;
    background-color: rgba(52, 60, 86, 0.7);
    border: 1px solid #133365;
    border-radius: 8px;
    padding: 20px;
    margin-bottom: 20px;
    
    .schedule-card {
      display: flex;
      justify-content: space-between;
      margin-bottom: 20px;
      
      .time-block {
        flex: 1;
        display: flex;
        flex-direction: column;
        align-items: center;
        padding: 15px;
        background-color: rgba(19, 51, 101, 0.5);
        border-radius: 8px;
        margin: 0 10px;
        
        &:first-child {
          margin-left: 0;
        }
        
        &:last-child {
          margin-right: 0;
        }
        
        .time-label {
          display: flex;
          align-items: center;
          margin-bottom: 15px;
          
          .time-icon {
            width: 30px;
            height: 30px;
            border-radius: 50%;
            margin-right: 10px;
          }
          
          span {
            font-size: 1.2em;
            color: #4dabf7;
          }
        }
        
        .time-value {
          font-size: 2.5em;
          font-weight: bold;
          margin-bottom: 10px;
          cursor: pointer;
          transition: color 0.3s;
          
          &:hover {
            color: #4dabf7;
          }
        }
        
        .time-description {
          font-size: 0.9em;
          color: #8E929E;
        }
      }
    }
    
    .schedule-info {
      display: flex;
      justify-content: space-between;
      
      .info-item {
        flex: 1;
        text-align: center;
        padding: 10px;
        
        .info-label {
          font-size: 1em;
          color: #8E929E;
          margin-bottom: 5px;
        }
        
        .info-value {
          font-size: 1.3em;
          color: #4dabf7;
          font-weight: bold;
        }
      }
    }
  }
  
  .efficiency-chart {
    flex: 1;
    background-color: rgba(52, 60, 86, 0.7);
    border: 1px solid #133365;
    border-radius: 8px;
    padding: 20px;
    
    h4 {
      margin: 0 0 20px;
      font-size: 1.3em;
      color: #4dabf7;
      text-align: center;
    }
    
    .chart-container {
      height: 300px;
      width: 100%;
    }
  }
}

.time-picker-dialog {
  background-color: #010f28;
  border: 1px solid #133365;
  
  ::v-deep .el-dialog__header {
    padding: 15px 20px;
    background-color: rgba(52, 60, 86, 0.7);
    border-bottom: 1px solid #133365;
    
    .el-dialog__title {
      color: #4dabf7;
      font-size: 1.2em;
    }
  }
  
  ::v-deep .el-dialog__body {
    color: #fff;
    padding: 20px;
  }
  
  .clock-container {
    display: flex;
    flex-direction: column;
    align-items: center;
    
    .clock {
      position: relative;
      width: 200px;
      height: 200px;
      margin-bottom: 20px;
      
      .clock-face {
        position: relative;
        width: 100%;
        height: 100%;
        background-color: rgba(19, 51, 101, 0.5);
        border: 2px solid #4dabf7;
        border-radius: 50%;
        
        .clock-center {
          position: absolute;
          top: 50%;
          left: 50%;
          width: 12px;
          height: 12px;
          background-color: #4dabf7;
          border-radius: 50%;
          transform: translate(-50%, -50%);
          z-index: 3;
        }
        
        .hour-mark {
          position: absolute;
          width: 30px;
          height: 30px;
          display: flex;
          justify-content: center;
          align-items: center;
          
          .hour-number {
            font-size: 1.2em;
            color: #fff;
          }
        }
        
        .clock-hand {
          position: absolute;
          bottom: 50%;
          left: 50%;
          transform-origin: bottom;
          z-index: 2;
          
          &.hour {
            width: 6px;
            height: 30%;
            background-color: #fff;
            border-radius: 3px;
          }
          
          &.minute {
            width: 4px;
            height: 40%;
            background-color: #4dabf7;
            border-radius: 2px;
          }
        }
      }
    }
    
    .time-display {
      width: 100%;
      margin-bottom: 20px;
      
      ::v-deep .el-input__inner {
        background-color: rgba(19, 51, 101, 0.5);
        border-color: #133365;
        color: #fff;
        text-align: center;
      }
    }
  }
  
  .dialog-footer {
    text-align: center;
    margin-bottom: 15px;
  }
  
  .recommendation-text {
    margin-top: 15px;
    padding: 10px;
    background-color: rgba(19, 51, 101, 0.5);
    border-radius: 4px;
    font-size: 0.9em;
    line-height: 1.5;
    color: #4dabf7;
  }
}
</style>
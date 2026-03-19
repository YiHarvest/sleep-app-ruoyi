<template>
  <section class="stimulus-control-container">
    <!-- 初始设置界面 -->
    <div v-if="!countdownStarted" class="setup-screen">
      <div class="setup-header">
        <h3>刺激控制</h3>
        <p class="subtitle">刺激控制技术帮助您在床上所待时间不超过设定时间，提高睡眠效率</p>
      </div>
      
      <div class="timer-setup">
        <div class="timer-display">
          <span class="timer-value">{{ formatTime(countdownTime) }}</span>
        </div>
        
        <div class="timer-controls">
          <el-slider
            v-model="countdownTime"
            :min="1"
            :max="60"
            :step="1"
            :format-tooltip="formatMinutes"
            class="time-slider"
          ></el-slider>
          <div class="time-label">调整时间（分钟）</div>
        </div>
        
        <el-button type="primary" class="start-button" @click="startCountdown">开始</el-button>
      </div>
    </div>
    
    <!-- 倒计时界面 -->
    <div v-else class="countdown-screen">
      <!-- 倒计时显示 -->
      <div class="countdown-display">
        <div class="countdown-time">{{ formatTime(remainingTime) }}</div>
      </div>
      
      <!-- 睡眠状态条 -->
      <div class="sleep-status-bar">
        <div class="status-bar-container">
          <div
            style="width: 100%; margin-top: 20px; height: 60%; padding: 0 6%; display: flex;"
          >
            <div
              style="width: 1.6%; height: 100%"
              v-for="(item, index) in statuSarr"
              :key="index"
              :style="{ background: filter(item) }"
            ></div>
          </div>
        </div>
        
        <div class="status-legend">
          <div class="legend-item">
            <div class="color-box" style="background: #218432;"></div>
            <div class="legend-text">在床</div>
          </div>
          <div class="legend-item">
            <div class="color-box" style="background: #9e4839;"></div>
            <div class="legend-text">离床</div>
          </div>
          <div class="legend-item">
            <div class="color-box" style="background: #7249b7;"></div>
            <div class="legend-text">体动</div>
          </div>
          <div class="legend-item">
            <div class="color-box" style="background: #4fdadf;"></div>
            <div class="legend-text">打鼾</div>
          </div>
          <div class="legend-item">
            <div class="color-box" style="background: #ea5f7e;"></div>
            <div class="legend-text">坐起</div>
          </div>
          <div class="legend-item">
            <div class="color-box" style="background: #999dd4;"></div>
            <div class="legend-text">睡眠</div>
          </div>
        </div>
      </div>
      
      <!-- 退出按钮 -->
      <el-button type="danger" class="exit-button" @click="exitCountdown">退出刺激控制</el-button>
      
      <!-- 放松训练弹窗 -->
      <el-dialog
        title="提示"
        :visible.sync="showRelaxationDialog"
        width="80%"
        :before-close="closeRelaxationDialog"
        custom-class="relaxation-dialog"
      >
        <div class="dialog-content">
          <h3>您似乎还没有入睡</h3>
          <p>建议您尝试以下放松训练，帮助您更好地入睡</p>
          <RelaxationTraining ref="relaxationTraining"></RelaxationTraining>
        </div>
        <span slot="footer" class="dialog-footer">
          <el-button @click="closeRelaxationDialog">关闭</el-button>
          <el-button type="primary" @click="returnToMain">返回主页</el-button>
        </span>
      </el-dialog>
    </div>
  </section>
</template>

<script>
import RelaxationTraining from "./RelaxationTraining.vue";

export default {
  name: "StimulusControl",
  components: {
    RelaxationTraining
  },
  data() {
    return {
      countdownTime: 20, // 默认20分钟
      remainingTime: 0,
      countdownStarted: false,
      countdownTimer: null,
      showRelaxationDialog: false,
      statuSarr: [], // 睡眠状态数组
      isSleeping: false // 用户是否进入睡眠状态
    };
  },
  mounted() {
    // 初始化睡眠状态数组
    this.initStatusArray();
    
    // 模拟接收睡眠状态数据
    this.startReceivingSleepData();
  },
  beforeDestroy() {
    // 清除定时器
    if (this.countdownTimer) {
      clearInterval(this.countdownTimer);
    }
    
    // 清除睡眠数据模拟
    if (this.sleepDataTimer) {
      clearInterval(this.sleepDataTimer);
    }
  },
  methods: {
    // 格式化时间显示
    formatTime(seconds) {
      const minutes = Math.floor(seconds / 60);
      const remainingSeconds = seconds % 60;
      return `${minutes.toString().padStart(2, '0')}:${remainingSeconds.toString().padStart(2, '0')}`;
    },
    
    // 格式化分钟显示
    formatMinutes(val) {
      return `${val} 分钟`;
    },
    
    // 开始倒计时
    startCountdown() {
      this.remainingTime = this.countdownTime * 60;
      this.countdownStarted = true;
      
      this.countdownTimer = setInterval(() => {
        if (this.remainingTime > 0) {
          this.remainingTime--;
        } else {
          clearInterval(this.countdownTimer);
          this.countdownFinished();
        }
      }, 1000);
    },
    
    // 倒计时结束处理
    countdownFinished() {
      // 检查用户是否进入睡眠状态
      if (!this.isSleeping) {
        // 如果没有入睡，显示放松训练弹窗
        this.showRelaxationDialog = true;
      }
      // 如果已入睡，保持界面不变，倒计时保持归零状态
    },
    
    // 退出倒计时
    exitCountdown() {
      if (this.countdownTimer) {
        clearInterval(this.countdownTimer);
      }
      this.countdownStarted = false;
      this.remainingTime = 0;
    },
    
    // 关闭放松训练弹窗
    closeRelaxationDialog() {
      this.showRelaxationDialog = false;
    },
    
    // 返回主页
    returnToMain() {
      this.showRelaxationDialog = false;
      this.countdownStarted = false;
    },
    
    // 初始化睡眠状态数组
    initStatusArray() {
      // 初始化60个状态，对应一分钟的数据
      this.statuSarr = Array(60).fill(1); // 默认都是在床状态(1)
    },
    
    // 模拟接收睡眠状态数据
    startReceivingSleepData() {
      // 模拟每秒接收一次数据
      this.sleepDataTimer = setInterval(() => {
        // 随机生成睡眠状态 (1-6)
        // 1: 在床, 2: 离床, 3: 体动, 4: 打鼾, 5: 坐起, 6: 睡眠
        const newStatus = Math.floor(Math.random() * 6) + 1;
        
        // 将新状态添加到数组开头，并移除最后一个元素，保持数组长度不变
        this.statuSarr.unshift(newStatus);
        this.statuSarr.pop();
        
        // 检查是否进入睡眠状态 (状态6表示睡眠)
        // 如果最近10个状态中有超过5个是睡眠状态，则认为用户已入睡
        const recentStatuses = this.statuSarr.slice(0, 10);
        const sleepCount = recentStatuses.filter(status => status === 6).length;
        
        this.isSleeping = sleepCount > 5;
      }, 1000);
    },
    
    // 根据状态值返回对应的颜色
    filter(item) {
      switch (item) {
        case 1:
          return "#218432"; // 在床
        case 2:
          return "#9e4839"; // 离床
        case 3:
          return "#7249b7"; // 体动
        case 4:
          return "#4fdadf"; // 打鼾
        case 5:
          return "#ea5f7e"; // 坐起
        case 6:
          return "#999dd4"; // 睡眠
        default:
          return "#218432";
      }
    }
  }
};
</script>

<style lang="scss" scoped>
.stimulus-control-container {
  width: 100%;
  height: 100%;
  background: #010f28;
  color: #fff;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  
  .setup-screen {
    width: 80%;
    max-width: 800px;
    display: flex;
    flex-direction: column;
    align-items: center;
    
    .setup-header {
      text-align: center;
      margin-bottom: 40px;
      
      h3 {
        font-size: 36px;
        margin-bottom: 10px;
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
        font-size: 18px;
        color: #a2bef0;
      }
    }
    
    .timer-setup {
      width: 100%;
      display: flex;
      flex-direction: column;
      align-items: center;
      
      .timer-display {
        font-size: 72px;
        font-weight: bold;
        margin-bottom: 30px;
        color: #f9fafe;
      }
      
      .timer-controls {
        width: 80%;
        margin-bottom: 40px;
        
        .time-slider {
          margin-bottom: 10px;
        }
        
        .time-label {
          text-align: center;
          color: #a2bef0;
        }
      }
      
      .start-button {
        font-size: 20px;
        padding: 12px 40px;
        border-radius: 4px;
        background: linear-gradient(to right, #3a8ee6, #5cadff);
        border: none;
      }
    }
  }
  
  .countdown-screen {
    width: 100%;
    height: 100%;
    background: #000;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    padding: 50px 0;
    
    .countdown-display {
      margin-top: 50px;
      
      .countdown-time {
        font-size: 120px;
        font-weight: bold;
        color: #f9fafe;
        text-shadow: 0 0 20px rgba(255, 255, 255, 0.5);
      }
    }
    
    .sleep-status-bar {
      width: 100%;
      padding: 0 20px;
      
      .status-bar-container {
        width: 100%;
        height: 80px;
        border: 1px solid #14376b;
        border-radius: 4px;
        background: rgba(36, 41, 75, 0.5);
      }
      
      .status-legend {
        width: 100%;
        display: flex;
        justify-content: center;
        align-items: center;
        margin-top: 10px;
        
        .legend-item {
          display: flex;
          align-items: center;
          margin: 0 10px;
          
          .color-box {
            width: 20px;
            height: 20px;
            margin-right: 5px;
          }
          
          .legend-text {
            font-size: 16px;
            color: #fff;
          }
        }
      }
    }
    
    .exit-button {
      margin-top: 30px;
      font-size: 18px;
      padding: 10px 30px;
      border-radius: 4px;
      background: #f56c6c;
      border: none;
    }
  }
}

.relaxation-dialog {
  background: #010f28;
  border: 1px solid #14376b;
  
  .el-dialog__header {
    background: #14376b;
    
    .el-dialog__title {
      color: #fff;
    }
  }
  
  .el-dialog__body {
    color: #fff;
    
    .dialog-content {
      h3 {
        font-size: 24px;
        margin-bottom: 10px;
        color: #f9fafe;
      }
      
      p {
        font-size: 16px;
        margin-bottom: 20px;
        color: #a2bef0;
      }
    }
  }
  
  .el-dialog__footer {
    border-top: 1px solid #14376b;
  }
}
</style>
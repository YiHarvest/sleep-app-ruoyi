<template>
  <section class="relaxation-training-container">
    <div class="training-header">
      <h3>放松训练</h3>
      <p class="subtitle">选择以下放松训练音频，帮助您缓解压力，改善睡眠</p>
    </div>
    
    <div class="training-cards">
      <div v-for="(audio, index) in audioList" :key="index" class="audio-card" @click="selectAudio(audio)">
        <div class="card-image">
          <img :src="audio.image" alt="放松训练图片">
          <div class="duration">{{ audio.duration }}</div>
        </div>
        <div class="card-content">
          <h4>{{ audio.title }}</h4>
          <p>{{ audio.description }}</p>
        </div>
      </div>
    </div>
    
    <div class="audio-player" v-if="selectedAudio">
      <div class="player-header">
        <h4>{{ selectedAudio.title }}</h4>
        <el-button type="text" icon="el-icon-close" @click="closePlayer"></el-button>
      </div>
      
      <div class="waveform-container" ref="waveform"></div>
      
      <div class="player-controls">
        <el-button type="text" :icon="isPlaying ? 'el-icon-video-pause' : 'el-icon-video-play'" @click="togglePlay"></el-button>
        <div class="progress-container">
          <div class="time current-time">{{ formatTime(currentTime) }}</div>
          <el-slider v-model="progress" @change="seekTo" :show-tooltip="false"></el-slider>
          <div class="time total-time">{{ formatTime(duration) }}</div>
        </div>
        <el-button type="text" icon="el-icon-refresh-left" @click="skipBackward"></el-button>
        <el-button type="text" icon="el-icon-refresh-right" @click="skipForward"></el-button>
        <el-dropdown trigger="click" @command="handleVolumeChange">
          <el-button type="text" :icon="volumeIcon"></el-button>
          <el-dropdown-menu slot="dropdown" class="volume-dropdown">
            <div class="volume-slider">
              <el-slider v-model="volume" vertical height="100px" @change="changeVolume"></el-slider>
            </div>
          </el-dropdown-menu>
        </el-dropdown>
      </div>
      
      <div class="audio-description">
        <h5>训练说明</h5>
        <p>{{ selectedAudio.fullDescription }}</p>
      </div>
    </div>
  </section>
</template>

<script>
import WaveSurfer from 'wavesurfer.js'

export default {
  name: 'RelaxationTraining',
  data() {
    return {
      audioList: [
        {
          id: 1,
          title: '肌肉渐进式放松训练',
          description: '通过有意识地紧张和放松不同肌肉群，帮助您缓解身体紧张',
          fullDescription: '肌肉渐进式放松训练是一种通过有意识地紧张和放松不同肌肉群来减轻身体紧张的技术。这种方法可以帮助您识别身体紧张的感觉，并学习如何主动放松这些区域。训练过程中，您将按照指导依次紧张和放松从脚到头的各个肌肉群，每组肌肉紧张5-7秒，然后放松30秒。通过定期练习，您将能够更快地识别和缓解日常生活中的身体紧张。',
          image: require('@/assets/bedroom/xiaojin.jpg'),
          audioSrc: 'https://example.com/audio/progressive-muscle-relaxation.mp3',
          duration: '15:30'
        },
        {
          id: 2,
          title: '呼吸冥想',
          description: '专注于呼吸的冥想练习，帮助平静思绪，减轻焦虑',
          fullDescription: '呼吸冥想是一种简单而有效的放松技术，通过将注意力集中在呼吸上来平静思绪。在这个练习中，您将学习如何深呼吸并观察呼吸的自然节奏，不加判断地觉察每一次吸气和呼气。当思绪游走时，温和地将注意力带回到呼吸上。这种练习可以帮助降低压力水平，减轻焦虑，并在睡前平静心灵，为良好的睡眠做准备。',
          image: require('@/assets/bedroom/xiaobai.jpg'),
          audioSrc: 'https://example.com/audio/breathing-meditation.mp3',
          duration: '10:15'
        },
        {
          id: 3,
          title: '深呼吸练习',
          description: '学习腹式呼吸技巧，帮助激活副交感神经系统，促进放松',
          fullDescription: '深呼吸练习，也称为腹式呼吸，是一种通过深而缓慢的呼吸来激活身体放松反应的技术。在这个练习中，您将学习如何用腹部而不是胸部呼吸，这有助于激活副交感神经系统，降低心率和血压。练习时，将一只手放在胸部，另一只手放在腹部，吸气时让腹部膨胀，呼气时让腹部收缩。每次呼吸都应该缓慢而深长，帮助您的身体进入放松状态。',
          image: require('@/assets/bedroom/xiaojin.jpg'),
          audioSrc: 'https://example.com/audio/deep-breathing.mp3',
          duration: '08:45'
        },
        {
          id: 4,
          title: '正念放松',
          description: '通过正念练习，培养当下觉知，减轻压力和焦虑',
          fullDescription: '正念放松是一种通过培养对当下时刻的觉知来减轻压力的练习。在这个引导式冥想中，您将学习如何以不加评判的态度关注当前的感受、思想和身体感觉。这种练习帮助您与当下保持联系，减少对过去的反刍和对未来的担忧，这些常常是睡眠问题的根源。通过定期练习正念，您可以培养更平静、更专注的心态，改善睡眠质量。',
          image: require('@/assets/bedroom/xiaobai.jpg'),
          audioSrc: 'https://example.com/audio/mindfulness-relaxation.mp3',
          duration: '12:20'
        }
      ],
      selectedAudio: null,
      wavesurfer: null,
      isPlaying: false,
      currentTime: 0,
      duration: 0,
      progress: 0,
      volume: 70,
      volumeIcon: 'el-icon-turn-off-microphone'
    }
  },
  computed: {
    volumeIcon() {
      if (this.volume === 0) {
        return 'el-icon-turn-off-microphone'
      } else if (this.volume < 50) {
        return 'el-icon-microphone'
      } else {
        return 'el-icon-mic'
      }
    }
  },
  methods: {
    selectAudio(audio) {
      this.selectedAudio = audio
      this.$nextTick(() => {
        this.initWaveSurfer()
      })
    },
    closePlayer() {
      if (this.wavesurfer) {
        this.wavesurfer.destroy()
      }
      this.selectedAudio = null
      this.isPlaying = false
      this.currentTime = 0
      this.duration = 0
      this.progress = 0
    },
    initWaveSurfer() {
      if (this.wavesurfer) {
        this.wavesurfer.destroy()
      }
      
      // 创建WaveSurfer实例
      this.wavesurfer = WaveSurfer.create({
        container: this.$refs.waveform,
        waveColor: '#4dabf7',
        progressColor: '#1890ff',
        cursorColor: '#f5f5f5',
        barWidth: 2,
        barRadius: 3,
        cursorWidth: 1,
        height: 80,
        barGap: 3,
        responsive: true,
        normalize: true,
        backend: 'WebAudio'
      })
      
      // 加载音频
      this.wavesurfer.load(this.selectedAudio.audioSrc)
      
      // 设置音量
      this.wavesurfer.setVolume(this.volume / 100)
      
      // 事件监听
      this.wavesurfer.on('ready', () => {
        this.duration = this.wavesurfer.getDuration()
        // 自动播放
        this.wavesurfer.play()
        this.isPlaying = true
      })
      
      this.wavesurfer.on('audioprocess', () => {
        this.currentTime = this.wavesurfer.getCurrentTime()
        this.progress = (this.currentTime / this.duration) * 100
      })
      
      this.wavesurfer.on('finish', () => {
        this.isPlaying = false
      })
      
      this.wavesurfer.on('error', (err) => {
        console.error('WaveSurfer error:', err)
        this.$message.error('音频加载失败，请稍后再试')
      })
    },
    togglePlay() {
      if (!this.wavesurfer) return
      
      if (this.isPlaying) {
        this.wavesurfer.pause()
      } else {
        this.wavesurfer.play()
      }
      
      this.isPlaying = !this.isPlaying
    },
    seekTo(value) {
      if (!this.wavesurfer) return
      
      const seekTime = (value / 100) * this.duration
      this.wavesurfer.seekTo(value / 100)
      this.currentTime = seekTime
    },
    skipBackward() {
      if (!this.wavesurfer) return
      
      const newTime = Math.max(0, this.currentTime - 10)
      this.wavesurfer.seekTo(newTime / this.duration)
      this.currentTime = newTime
    },
    skipForward() {
      if (!this.wavesurfer) return
      
      const newTime = Math.min(this.duration, this.currentTime + 10)
      this.wavesurfer.seekTo(newTime / this.duration)
      this.currentTime = newTime
    },
    changeVolume(value) {
      if (!this.wavesurfer) return
      
      this.wavesurfer.setVolume(value / 100)
    },
    handleVolumeChange(command) {
      // 处理音量下拉菜单命令
    },
    formatTime(seconds) {
      if (!seconds || isNaN(seconds)) return '00:00'
      
      const mins = Math.floor(seconds / 60)
      const secs = Math.floor(seconds % 60)
      
      return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`
    }
  }
}
</script>

<style lang="scss" scoped>
.relaxation-training-container {
  display: flex;
  flex-direction: column;
  height: 100%;
  background-color: #010f28;
  border: 1px solid #133365;
  border-radius: 4px;
  color: #fff;
  overflow-y: auto;
  
  .training-header {
    padding: 20px;
    text-align: center;
    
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
  
  .training-cards {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 20px;
    padding: 0 20px 20px;
    
    .audio-card {
      background-color: rgba(52, 60, 86, 0.7);
      border: 1px solid #133365;
      border-radius: 8px;
      overflow: hidden;
      transition: transform 0.3s, box-shadow 0.3s;
      cursor: pointer;
      
      &:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 20px rgba(0, 0, 0, 0.3);
      }
      
      .card-image {
        position: relative;
        height: 160px;
        overflow: hidden;
        
        img {
          width: 100%;
          height: 100%;
          object-fit: cover;
          transition: transform 0.3s;
        }
        
        .duration {
          position: absolute;
          bottom: 10px;
          right: 10px;
          background-color: rgba(0, 0, 0, 0.7);
          color: white;
          padding: 4px 8px;
          border-radius: 4px;
          font-size: 0.8em;
        }
      }
      
      .card-content {
        padding: 15px;
        
        h4 {
          margin: 0 0 10px;
          font-size: 1.2em;
          color: #4dabf7;
        }
        
        p {
          margin: 0;
          color: #bbb;
          font-size: 0.9em;
          line-height: 1.5;
        }
      }
    }
  }
  
  .audio-player {
    margin: 0 20px 20px;
    background-color: rgba(19, 51, 101, 0.7);
    border: 1px solid #133365;
    border-radius: 8px;
    padding: 20px;
    
    .player-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 15px;
      
      h4 {
        margin: 0;
        font-size: 1.3em;
        color: #4dabf7;
      }
    }
    
    .waveform-container {
      height: 80px;
      background-color: rgba(0, 0, 0, 0.2);
      border-radius: 4px;
      margin-bottom: 15px;
    }
    
    .player-controls {
      display: flex;
      align-items: center;
      margin-bottom: 20px;
      
      .el-button {
        font-size: 1.5em;
        color: #4dabf7;
        padding: 0 10px;
      }
      
      .progress-container {
        flex: 1;
        display: flex;
        align-items: center;
        margin: 0 15px;
        
        .time {
          font-size: 0.9em;
          color: #8E929E;
          width: 45px;
          text-align: center;
        }
        
        .el-slider {
          flex: 1;
          margin: 0 10px;
          
          ::v-deep .el-slider__runway {
            height: 6px;
            background-color: rgba(255, 255, 255, 0.1);
          }
          
          ::v-deep .el-slider__bar {
            height: 6px;
            background-color: #4dabf7;
          }
          
          ::v-deep .el-slider__button-wrapper {
            top: -14px;
            width: 14px;
            height: 14px;
          }
          
          ::v-deep .el-slider__button {
            width: 14px;
            height: 14px;
            border: 2px solid #4dabf7;
            background-color: #fff;
          }
        }
      }
    }
    
    .audio-description {
      background-color: rgba(0, 0, 0, 0.2);
      border-radius: 8px;
      padding: 15px;
      
      h5 {
        margin: 0 0 10px;
        font-size: 1.1em;
        color: #4dabf7;
      }
      
      p {
        margin: 0;
        line-height: 1.6;
        color: #ddd;
      }
    }
  }
}

.volume-dropdown {
  padding: 0;
  background-color: transparent;
  border: none;
  box-shadow: none;
  
  .volume-slider {
    background-color: rgba(52, 60, 86, 0.9);
    border: 1px solid #133365;
    border-radius: 4px;
    padding: 10px;
    
    ::v-deep .el-slider__runway {
      background-color: rgba(255, 255, 255, 0.1);
    }
    
    ::v-deep .el-slider__bar {
      background-color: #4dabf7;
    }
    
    ::v-deep .el-slider__button {
      border: 2px solid #4dabf7;
      background-color: #fff;
    }
  }
}
</style>
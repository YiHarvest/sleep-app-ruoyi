<template>
  <div class="containerSleep">
    <div class="headt">
      体验报告
      <img
        src="@/assets/images/close.png"
        style="position: absolute; right: 20px; cursor: pointer"
        @click="closecd"
      />
    </div>
    <div
      style="width: 100%; height: 90%; overflow-y: scroll; padding-bottom: 40px;overflow-x: hidden;"
    >
      <!-- 第一个 -->
      <div
        style="
          width: 100%;
          height: 150px;
          display: flex;
          justify-content: center;
          align-items: center;
          margin-top: 10px;
        "
      >
        <div
          style="
            width: 96%;
            height: 90%;
            background: #373949;
            border-radius: 6px;
            color: #fff;
            font-size: 24px;
            padding-left: 30px;
            line-height: 40px;
            display: flex;
            flex-direction: column;
            justify-content: center;
          "
        >
          <div>产品: {{sleepData.deviceName}}</div>
          <div>时间: {{ sleepData.sleepDate.replace('T',' ')}}</div>
        </div>
      </div>
      <!-- 第二个 -->
      <div
        style="
          width: 100%;
          height: 950px;
          display: flex;
          justify-content: center;
          align-items: center;
          margin-top: -28px;
        "
      >
        <div
          style="
            width: 96%;
            height: 90%;
            background: #373949;
            border-radius: 6px;
          "
        >
          <div
            style="
              width: 100%;
              height: 30px;
              padding-left: 16px;
              padding-top: 10px;
            "
          >
            <div
              style="
                font-size: 28px;
                color: #fff;
                margin-top: 10px;
                display: flex;
                align-items: center;
              "
            >
              <div
                style="
                  width: 6px;
                  height: 26px;
                  background: #fff;
                  margin-right: 10px;
                "
              ></div>
              <div>睡眠记录：</div>
            </div>
          </div>
          <div style="width: 100%; height: 360px; margin-top: 30px">
            <div style="width: 100%; height: 30%; display: flex">
              <div style="width: 33%; height: 100%; padding: 20px">
                <div
                  style="
                    display: flex;
                    align-items: center;
                    color: #fff;
                    font-size: 24px;
                  "
                >
                  <img src="@/assets/images/time.png" style="width: 24px" />
                  <div style="margin-left: 10px">上床时间</div>
                </div>
                <div
                  style="
                    font-size: 25px;
                    font-weight: 700;
                    color: #fff;
                    margin-top: 15px;
                    margin-left: 30px;
                  "
                >
                {{ sleepData.bedTime.split(' ')[1]}}
                </div>
              </div>
              <div style="width: 33%; height: 100%; padding: 20px">
                <div
                  style="
                    display: flex;
                    align-items: center;
                    color: #fff;
                    font-size: 24px;
                  "
                >
                  <img src="@/assets/images/time.png" style="width: 24px" />
                  <div style="margin-left: 10px">起床时间</div>
                </div>
                <div
                  style="
                    font-size: 25px;
                    font-weight: 700;
                    color: #fff;
                    margin-top: 15px;
                    margin-left: 30px;
                  "
                >
                {{ sleepData.leaveBedTime.split(' ')[1]}}
                </div>
              </div>
              <div style="width: 33%; height: 100%; padding: 20px">
                <div
                  style="
                    display: flex;
                    align-items: center;
                    color: #fff;
                    font-size: 24px;
                  "
                >
                  <img src="@/assets/images/time.png" style="width: 24px" />
                  <div style="margin-left: 10px">在床时长</div>
                </div>
                <div
                  style="
                    font-size: 30px;
                    font-weight: 700;
                    color: #fff;
                    margin-top: 15px;
                    margin-left: 40px;
                    display: flex;
                    align-items: center;
                  "
                >
                  <div>{{sleepData.totalOnBed}}</div>
                  <div style="font-size: 22px; margin-left: 3px">分钟</div>
                </div>
              </div>
            </div>
            <!--  -->
            <div style="width: 100%; height: 30%; display: flex">
              <div style="width: 33%; height: 100%; padding: 20px">
                <div
                  style="
                    display: flex;
                    align-items: center;
                    color: #fff;
                    font-size: 24px;
                  "
                >
                  <img src="@/assets/images/time.png" style="width: 24px" />
                  <div style="margin-left: 10px">入睡时间</div>
                </div>
                <div
                  style="
                    font-size: 30px;
                    font-weight: 700;
                    color: #fff;
                    margin-top: 15px;
                    margin-left: 40px;
                    display: flex;
                    align-items: center;
                  "
                >
                  <div>{{ sleepData.sleepLatency}}</div>
                  <div style="font-size: 22px; margin-left: 3px">分钟</div>
                </div>
              </div>
              <div style="width: 33%; height: 100%; padding: 20px">
                <div
                  style="
                    display: flex;
                    align-items: center;
                    color: #fff;
                    font-size: 24px;
                  "
                >
                  <img src="@/assets/images/time.png" style="width: 24px" />
                  <div style="margin-left: 10px">睡眠时长</div>
                </div>
                <div
                  style="
                    font-size: 30px;
                    font-weight: 700;
                    color: #fff;
                    margin-top: 15px;
                    margin-left: 40px;
                    display: flex;
                    align-items: center;
                  "
                >
                  <div>{{sleepData.totalDurationOfSleep}}</div>
                  <div style="font-size: 22px; margin-left: 3px">分钟</div>
                </div>
              </div>
              <div style="width: 33%; height: 100%; padding: 20px">
                <div
                  style="
                    display: flex;
                    align-items: center;
                    color: #fff;
                    font-size: 24px;
                  "
                >
                  <img src="@/assets/images/fanshen.png" style="width: 24px" />
                  <div style="margin-left: 10px">体动次数</div>
                </div>
                <div
                  style="
                    font-size: 30px;
                    font-weight: 700;
                    color: #fff;
                    margin-top: 15px;
                    margin-left: 40px;
                    display: flex;
                    align-items: center;
                  "
                >
                <div>{{ sleepData.turnOverCount}}</div>
                  <div style="font-size: 22px; margin-left: 3px">次</div>
                </div>
              </div>
            </div>
            <!--  -->
            <div style="width: 100%; height: 30%; display: flex">
              <div style="width: 33%; height: 100%; padding: 20px">
                <div
                  style="
                    display: flex;
                    align-items: center;
                    color: #fff;
                    font-size: 24px;
                  "
                >
                  <img src="@/assets/images/dahan.png" style="width: 24px" />
                  <div style="margin-left: 10px">打鼾次数</div>
                </div>
                <div
                  style="
                    font-size: 30px;
                    font-weight: 700;
                    color: #fff;
                    margin-top: 15px;
                    margin-left: 40px;
                    display: flex;
                    align-items: center;
                  "
                >
                <div>{{ sleepData.snoreCount}}</div>
                  <div style="font-size: 22px; margin-left: 3px">次</div>
                </div>
              </div>
              <div style="width: 33%; height: 100%; padding: 20px">
                <div
                  style="
                    display: flex;
                    align-items: center;
                    color: #fff;
                    font-size: 24px;
                  "
                >
                  <img src="@/assets/images/xiaolv.png" style="width: 24px" />
                  <div style="margin-left: 10px">睡眠效率</div>
                </div>
                <div
                  style="
                    font-size: 30px;
                    font-weight: 700;
                    color: #fff;
                    margin-top: 15px;
                    margin-left: 40px;
                    display: flex;
                    align-items: center;
                  "
                >
                <div>{{ sleepData.sleepEff.toFixed(2) * 100}}</div>
                  <div style="font-size: 22px; margin-left: 3px">%</div>
                </div>
              </div>
            </div>
            <!-- ------ -->
            <div
              style="
                width: 100%;
                height: 30px;
                padding-left: 16px;
                padding-top: 20px;
              "
            >
              <div
                style="
                  font-size: 28px;
                  color: #fff;
                  margin-top: 10px;
                  display: flex;
                  align-items: center;
                "
              >
                <div
                  style="
                    width: 6px;
                    height: 26px;
                    background: #fff;
                    margin-right: 10px;
                  "
                ></div>
                <div>睡眠呼吸心率统计：</div>
              </div>
            </div>
            <div style="width: 100%; height: 380px; margin-top: 50px">
              <heart ref="heart"></heart>
            </div>
          </div>
        </div>
      </div>
      <!-- 第三个 -->
      <div
        style="
          width: 100%;
          height: 200px;
          display: flex;
          margin-top: -28px;
          padding-left: 20px;
          flex-direction: column;
        "
      >
        <div style="width: 100%; height: 30px; padding-left: 10px">
          <div
            style="
              font-size: 28px;
              color: #fff;
              margin-top: 10px;
              display: flex;
              align-items: center;
            "
          >
            <div
              style="
                width: 6px;
                height: 26px;
                background: #fff;
                margin-right: 10px;
              "
            ></div>
            <div>睡眠环境：</div>
          </div>
        </div>
        <div
          style="width: 100%; height: 160px; margin-top: 30px; display: flex"
        >
          <div
            style="
              width: 21%;
              height: 80%;
              background: #373949;
              border-radius: 4px;
            "
            v-for="(item, index) in sleepBox"
            :key="index"
            :class="{ ml30: index > 0 }"
          >
            <div class="headbox">
              <img  :src="require(`../assets/device/icon${index+1}.png`)" style="width: 15%" />
              <div style="margin-left: 7px; color: #fff; font-size: 24px">
                {{ item.name }}
              </div>
            </div>
            <div class="bottombox">
              <div style="font-size: 3em;font-size:43px;font-weight:700" >{{ item.value }}</div>
              <div
                class="boxText2"
                style="
                  font-size: 2.2em;
                  margin-left: 3%;
                  margin-top: 2%;
                  font-family: 'yahei' !important;
                  color:#fff
                "
              >
                {{item.dw}}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import heart from "./heart.vue";
export default {
  name: "",
  props: {
    sleepData: {
      type: Object,
      default:{
        sleepDate:'',
        bedTime:'',
        leaveBedTime:'',
        sleepEff:0
      }
    },
  },
  data() {
    return {
      sleepBox: [
        { name: "室温", type: 1,value:'' ,dw:'℃'},
        { name: "二氧化碳", type: 2 ,value:'',dw:'ppm'},
        { name: "室内光照", type: 3 ,value:'',dw:'lux'},
        { name: "室内噪音", type: 4,value:'',dw:'dB' },
      ],
    };
  },
  components: {
    heart,
  },
  methods: {
    closecd() {
      this.$emit("changeMode");
    },
    resize() {
      // this.$refs.heart.resize();
    },
    setData(){
     this.sleepBox[0].value = this.sleepData.roomTemperature.toFixed(1)
     this.sleepBox[1].value = this.sleepData.carbonDioxide.toFixed(0)
     this.sleepBox[2].value = this.sleepData.indoorLighting.toFixed(1)
     this.sleepBox[3].value = this.sleepData.indoorNoise.toFixed(1)
     this.$refs.heart.setData( this.sleepData.avgCount)
    }
  },
  mounted() {
    
  },
};
</script>

<style lang="scss" scoped>
.containerSleep {
  width: 100%;
  height: 100%;
  .headt {
    width: 100%;
    height: 90px;
    background: #454755;
    color: #fff;
    font-size: 40px;
    display: flex;
    justify-content: center;
    align-items: center;
    letter-spacing: 5px;
    position: relative;
  }
}
.headbox {
  width: 100%;
  height: 45%;
  padding-left: 5%;
  display: flex !important;
  align-items: center;
}
.bottombox {
    width: 100%;
    height: 60%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-top: -3%;
    color:#fff
  }
.ml30 {
  margin-left: 30px;
}
</style>
<style>
* {
  font-family: "等线" !important;
}
</style>

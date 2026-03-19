<template>
  <v-scale-screen :fullScreen="true">
    <div class="chat-box">
      <div class="logo">
        <img
          src="~@/assets/kindergartenScreen/logo.png"
          style="width: 200px; height: auto"
        />
      </div>
      <div class="titlebox">
        <div>北京一零一中教育集团</div>
        <div style="margin-top:20px;">物联网环境监控平台</div>
      </div>
      <div class="bottombox">
        <div class="smallbox" style="cursor: pointer" @click="jumpkindergartenScreen">
          <div>北京一零一中</div>
          <div style="margin-top:8px">实验幼儿园</div>
        </div>
        <div class="smallbox">
          <div>北京一零一中昌平</div>
          <div style="margin-top:8px">第一幼儿园</div>
        </div>
        <div class="smallbox">
          <div>北京一零一中昌平</div>
          <div style="margin-top:8px">第二幼儿园</div>
        </div>
      </div>
    </div>
  </v-scale-screen>
</template>

<script>
export default {
  data() {
    return {};
  },
  methods: {
    jumpkindergartenScreen(){
       window.open('/#/kindergartenScreen')
    }
  },
  components: {},
};
</script>
<style>
*{
  font-family:'等线' !important
}
</style>
<style lang="scss" scoped>
.chat-box {
  width: 100%;
  height: 100%;
  position: relative;
  background: url("~@/assets/kindergartenScreen/kindergartenBackground.png")
    no-repeat;
  background-size: 100% 100%;
}
.logo {
  width: 100%;
  height: 350px;
  display: flex;
  justify-content: center;
  align-items: center;
}
.titlebox {
  width: 100%;
  height: 240px;
  display: flex;
  flex-direction: column;
  color: #fff;
  font-size: 65px;
  justify-content: center;
  align-items: center;
  font-weight: 700;
  letter-spacing: 7px;
}
.bottombox {
  width: 100%;
  height: 300px;
  display: flex;
  align-items: center;
  padding: 100px;
  margin-top:60px;
  .smallbox {
    width: 576px;
    height: 240px;
    background: url("~@/assets/kindergartenScreen/currentI.png") no-repeat;
    background-size: 100% 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    color: #fff;
    font-weight: 700;
    font-size: 40px;
    letter-spacing: 4px;
    padding-top: 65px;
  }
}
</style>

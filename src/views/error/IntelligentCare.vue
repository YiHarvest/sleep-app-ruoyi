<template>
    <v-scale-screen :fullScreen="true">
      <div class="chat-box">
         <div class="title">
           <img src="~@/assets/kindergartenScreen/logo1.png" style="position: absolute;left:50px;">

           <img src="~@/assets/kindergartenScreen/titlekh2.png" alt="">
           
            <div style="display: flex;align-items: center;position: absolute;right:80px;">
              <img :src="user.avatar" style="width:70px;border-radius: 50%;" v-if="user.avatar">
              <img src="~@/assets/kindergartenScreen/tx.png" v-else>
              <el-dropdown trigger="click">
                  <span class="el-dropdown-link" style="font-size:24px;font-weight:100;margin-left:10px;cursor: pointer;">
                    {{user.name}}<i class="el-icon-arrow-down el-icon--right"></i>
                  </span>
                  <el-dropdown-menu slot="dropdown">
                    <el-dropdown-item divided @click.native="logout">退出登录</el-dropdown-item>
                  </el-dropdown-menu>
                </el-dropdown>
              <!-- <div style="font-size:30px;font-weight:100;margin-left:10px;cursor: pointer;">{{user.name}}</div> -->
               
            </div>
     
         </div>
         <div class="centerlist">
            <!-- <el-card style="width:11%;height:100%;margin-left:6%;display: flex;justify-content: center;align-items: center;" v-for="(item,index) in cardbox" :key="index" :class="{nomargin:index==0}">
              <div style="display: flex;flex-direction: column;justify-content: center;align-items: center;">
                <img :src="require(`../../assets/kindergartenScreen/icon${index+1}.png`)" style="height:65px;" >
                <div style="margin-top:15px;color:#487069;font-size:24px;font-family: pingfang;">{{item.title}}</div>
              </div>

            </el-card> -->
            <div style="padding-left:320px;display: flex;align-items: center;width: 100%;
                     justify-content: space-between;">
              <img src="~@/assets/kindergartenScreen/异常记录.png">
              <div style="float:right;position: relative;">
                  <el-input
                    placeholder="请输入想要查询的名称"
                    v-model="input"
                    clearable
                    style="width:300px;height:50px;margin-right:460px;">
                  </el-input>
                  <img src="~@/assets/kindergartenScreen/search.png" style="position: absolute;right:100px;top:6px;">
              </div>
            </div>
         </div>
         <div class="bottomList">
             <div class="leftcontainer">
                <div class="fjh" v-for="(item,index) in roomBox" :key="index" @click="changeCurrentIndex(index,item)">
                   <div class="picWz" v-if="currentIndex==index">
                    <img src="~@/assets/kindergartenScreen/current1.png" >
                    <div style="margin-left:20px;color:#ff8e17">{{item.name}}</div>
                   </div>
                   <div class="picWz" v-else>
                    <img src="~@/assets/kindergartenScreen/current.png" >
                    <div style="margin-left:20px;">{{ item.name }}</div>
                   </div>
                   <div class="line"></div>
                </div>
             </div>
             <div class="rightcontainer">
                <div class="smallcard" v-for="(item,index) in bottomArr" :key="index" :class="{mt:index>2,ml:index>=1}" @click="jumpInfo(item)">
          
                   <div class="bc">
                    <div style="display: flex;align-items: center;">
                     <img src="~@/assets/kindergartenScreen/data.png" style="width:auto;height:33px">

                    <div style="margin-left:5px;">{{ item.userName }}</div>
                  </div>
                         0{{ index+1 }}床
                   </div>
                   <div class="name" style="display:flex;justify-content: center;">
                
                    <img src="~@/assets/kindergartenScreen/睡眠记录.png">
                   
                   </div>
                   <div class="circle">

                     <div style="width:100%;height:100%;border:2px solid #93C7C7;border-radius: 20px;">
                      <div style="width:100%;height:100%;background: #FF7C7C;border-radius: 20px;display: flex;justify-content: space-around;align-items: center;color:#fff;font-size:40px;" v-if="item.status==21">
                        <img src="~@/assets/kindergartenScreen/icon11.png">
                        <div style="margin-left:-90px;">用户已跌倒</div>
                      </div>
                      <div style="width:100%;height:100%;background: #E2BD4B;border-radius: 20px;display: flex;justify-content: space-around;align-items: center;color:#fff;font-size:40px;" v-else-if="item.status!=21&&item.bedStatus==0">
                        <img src="~@/assets/kindergartenScreen/icon11.png">
                        <div style="margin-left:-90px;">用户已离床</div>
                      </div>

                      <div style="width:100%;height:100%;border-radius: 20px;display: flex;justify-content: space-around;align-items: center;color:#fff;font-size:26px;" v-else-if="item.status!=21&&item.bedStatus==1">
                        <div style="width:37%;height:100%;display: flex;justify-content: center;align-items: center;flex-direction: column;" :class="{red:item.heart>100}">
                           <div>{{ item.heart }}</div>
                           <div style="margin-top:11px;" v-if="item.heart>100">心率过快</div>
                           <div style="margin-top:11px;" v-else-if="item.heart<60">心率过缓</div>
                           <div style="margin-top:11px;" v-else>心率正常</div>
                        </div>
                        <div style="width:25%;height:100%;display: flex;justify-content: center;align-items: center;">
                          <img src="~@/assets/kindergartenScreen/icon12.png" v-if="item.heart>100">
                          <img src="~@/assets/kindergartenScreen/icon13.png" v-else-if="item.breath>20">
                        </div>
                        <div style="width:37%;height:100%;display: flex;justify-content: center;align-items: center;flex-direction: column;" :class="{red:item.breath>25}">
                           <div>{{ item.breath }}</div>
                           <div style="margin-top:11px;" v-if="item.breath<12">呼吸过缓</div>
                           <div style="margin-top:11px;" v-else-if="item.breath>20">呼吸急促</div>
                           <div style="margin-top:11px;" v-else>呼吸正常</div>
                        </div>
                        
                      </div>
                      <div style="width:100%;height:100%;background: #FF7C7C;border-radius: 20px;display: flex;justify-content: space-around;align-items: center;color:#fff;font-size:40px;" v-else>
                        <img src="~@/assets/kindergartenScreen/icon11.png">
                        <div style="margin-left:-90px;">设备已离线</div>
                      </div>
                    </div>
                   </div>
                </div>
             </div>
         </div>
      </div>
    </v-scale-screen>

</template>

<script>
import {
  roomList,
  BedList
} from "@/api/login";
export default {
  data() {
    return {
      cardbox:[{title:'看护中心'},{title:'用户信息'},{title:'设备信息'},{title:'睡眠记录'},{title:'异常记录'},{title:'通知公告'}],
      bottomArr:[{heart:90,breath:50},{heart:103,breath:50},{bedStatus:0,userName:'测试'}],
      currentIndex:0,
      roomBox:[],
      wxbox:[],
      status:1,
      input:'',
      user:{}
    };
  },
  methods: {
    changeCurrentIndex(i,item){
      this.currentIndex = i
      this.closeWebsocket()
      this.getbed(item.id)
    },
    jumpInfo(item){
      this.$router.push(`/PatientInformation?id=${item.sleepDeviceId}&bedId=${item.id}&userId=${item.userId}`)
    },
    getRoom(){
      roomList().then(res=>{
        this.roomBox = res.data.records
        this.getbed(this.roomBox[0].id)
      })
    },
    async logout() {
      this.$confirm('确定注销并退出系统吗？', '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(() => {
        this.$store.dispatch('LogOut').then(() => {
          location.reload()
        })
      }).catch(() => {});
    },
    getbed(id){
      BedList(id).then(res=>{
        this.bottomArr = res.data.records
        this.bottomArr.forEach(item=>{
          this.getWebsocket(item)
        })
      })
    },
    getWebsocket(item){
       if(!item.sleepDeviceId){return}
       var _this = this;
        let ws = 'ws' + item.id       
        _this[ws] = new WebSocket(`ws://124.222.15.162:8888/ws/health/${item.sleepDeviceId}`);
        _this.wxbox.push(ws)
        // 连接成功时触发
        _this[ws].onopen = function (item) {
          // console.log(item)
          console.log("链接成功");
        };
        // 连接失败时触发
        _this[ws].onerror = function () {
          console.log("链接失败");
        };
        // 发送数据
        // ws.send(); // 向服务端发送请求

        // 接收消息时触发
        _this[ws].onmessage = function (MessagEvent) {
          // console.log(MessagEvent)

          if (MessagEvent && MessagEvent.data) {
            let msg = JSON.parse(MessagEvent.data)
            // console.log(msg)

            _this.bottomArr.forEach(item=>{
              if(item.sleepDeviceId==msg.deviceId){
                if(msg.status==21){
                   item.status = 21
                }
                item.bedStatus = msg.bedStatus
                item.breath = msg.breath
                item.heart = msg.heart
              }
            })
          }
          _this.$forceUpdate()
        };
        // 连接关闭的回调函数
        _this[ws].onclose = function () {};
    },
    closeWebsocket(){
      console.log(this.wxbox)
      this.wxbox.forEach(item=>{
        this[item].close()
      })
    }
  },
  components: {
   
  },
  mounted(){
    this.getRoom()
    if(this.$store.getters.name){
     this.user = this.$store.getters
    }else{
      this.$router.push('/caregiverLogin')
    }
  },
  beforeDestroy(){
    this.closeWebsocket()
  }
};
</script>
<style scoped>
*{
  font-family: '等线' !important;
}
::v-deep .el-input input{
  width:700px;
  height:80px !important;
  font-size:22px !important;
  border-radius:100px;
  padding-left:25px;
  font-family: '等线' !important;
  background: #CADFDB;
  box-shadow: 0px 0px 15px 0px rgba(0, 0, 0, .05);
  margin-top:-14px;
}
::v-deep .el-input__inner::-webkit-input-placeholder {
  color:#85ABA9 !important
}
</style>
<style lang="scss" scoped>
.red{
  color:#FFA525;
}
.chat-box {
  width: 100%;
  height: 100%;
  position: relative;
  background: url("~@/assets/kindergartenScreen/khbg.png") no-repeat;
  background-size:100% 100%;
  .title{
    width:100%;
    height:120px;
    background: rgba(255,255,255,.5);
    display: flex;
    justify-content: center;
    align-items: center;
    font-size:66px;
    color:#fff;
    font-weight:700;
    font-family: 'pingfang';
    position: relative;
  }
  .centerlist{
    width:100%;
    height:150px;
    margin-top:30px;
    padding:0 1%;
    display: flex;
  }
}
.bottomList{
  width:100%;
  height: calc(100% - 300px);
  padding:40px 40px 20px 0px;
  display: flex;
  .leftcontainer{
    width:300px;
    height:135%;
    background: rgba(255,255,255,.7);
    // border-radius: 10px;
    overflow-y: scroll;
    position: relative;
    top:-220px;
    .fjh{
      width:100%;
      height: 90px;
      padding:0 40px;
      cursor: pointer;
      font-family: "pingfang";
      .picWz{
        width:100%;height:100%;
        display: flex;
        justify-content: center;
        align-items: center;
        color:#487069;
        font-size:30px;
      }
      .line{
        width:100%;
        height:1px;
        background: #cdcdcd;
      }
    }
  }
  .rightcontainer{
    width:1600px;
    height:100%;
    display: flex;
    flex-wrap: wrap;
    justify-content: flex-start;
    .smallcard{
      width:27%;
      height:44%;
      background: #4F8E8F;
      border-radius: 10px;
      margin-left:40px;
      cursor: pointer;
    }
    .bc{
      width:100%;
      height:70px;
      background: #37797B;
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-family: 'pinfang';
      color:#fff;
      font-size: 34px;
      padding:0 20px;
    }
    .name{
      width:100%;
      height:90px;
      display: flex;
      line-height:90px;
      color:#fff;font-size:34px;
      padding:0 30px;
      justify-content: space-between;
      align-items: center;
    }
    .circle{
      width:100%;
      height:130px;
      padding:0 20px;
    }
  }
}
.nomargin{
  margin-left:1% !important
}
.mt{
  margin-top:57px;
}
.ml{
  margin-left:110px !important;
}
</style>

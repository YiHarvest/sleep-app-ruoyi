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
               
            </div>
     
         </div>
      <div
        style="
          width: 100%;
          height: 85%;
          padding: 0 2%;
          margin-top: 1.5%;
          display: flex;
        "
      >
        <div
          style="
            width: 49%;
            height: 98%;
            background: #fbfaf5;
            border-radius: 10px;
          "
        >
        <div style="width:100%;height:70px;background: #F5FAFD;display: flex;align-items: center;padding-left:30px;">
           <span style="font-size:24px;cursor: pointer;" @click="back1">返回</span>
        </div>
          <div
            style="
              width: 100%;
              display: flex;
              justify-content: center;
              align-items: center;
              flex-direction: column;
              padding-top:30px;
            "
          >
          
           <div style="width:100%;height:65%;padding:0px 20px;display: flex;">
        
              <div>
                <img src="~@/assets/kindergartenScreen/user1.png" alt="" />
              </div>
              <div style="width:100%;height:100%;padding:0px 20px;">
                <div style="display: flex;align-items: center;">
                  <div style="font-size:30px;font-weight:700"> {{ userPatient.patientName}} </div>
                  <div style="font-size:20px;display: flex;margin-left:30px;">
                    <div style="background: #E1E1E1;border-radius: 4px;">入院时间</div>
                    <div style="margin-left:15px;color:#A9A9A9;">{{ userPatient.inTime.replace('T',' ')}}</div>
                  </div>
                </div>
                <div style="width:100%;height:80px;margin-top:20px;overflow-y: scroll;">
                  <div v-for="(item,index) in warminglist" :key="index" style="width:93%;height:70px;margin-top:10px;border-radius: 10px;display: flex;align-items: center;padding:0 5%;position: relative;" :style="styleExternalIcon(item)" >
                    <div style="display: flex;align-items: center;" v-if="item.warningType==1">
                      <img src="~@/assets/kindergartenScreen/xinl.png" style="height:40px"/>
                        <div style="margin-left:20px;">
                          <div style="font-size:22px">心率异常</div>
                          <div style="color:#A8A19A;margin-top:10px">{{item.createTime.replace('T',' ')}}</div>
                        </div>
                        <div style="position: absolute;right:40px">
                          <el-button type="text" style="font-size:23px;border-bottom:1px solid #45AAFF;color:#45AAFF" @click="ljcl(item)">立即处理</el-button>
                        </div>
                    </div>
                    <div style="display: flex;align-items: center;" v-if="item.warningType==2">
                    
                        <img src="~@/assets/kindergartenScreen/hux.png" style="height:40px"/>
                        <div style="margin-left:20px;">
                          <div style="font-size:22px">呼吸异常</div>
                          <div style="color:#A8A19A;margin-top:10px">{{item.createTime.replace('T',' ')}}</div>
                        </div>
                        <div style="position: absolute;right:40px">
                          <el-button type="text" style="font-size:23px;border-bottom:1px solid #45AAFF;color:#45AAFF" @click="ljcl(item)">立即处理</el-button>
                        </div>
                      
                    </div>
                    <div style="display: flex;align-items: center;" v-if="item.warningType==3">
                      <img src="~@/assets/kindergartenScreen/died.png" style="height:40px"/>
                      <div style="margin-left:20px;">
                        <div style="font-size:22px">用户跌倒</div>
                        <div style="color:#A8A19A;margin-top:10px">{{item.createTime.replace('T',' ')}}</div>
                      </div>
                      <div style="position: absolute;right:40px">
                        <el-button type="text" style="font-size:23px;border-bottom:1px solid #45AAFF;color:#45AAFF" @click="ljcl(item)">立即处理</el-button>
                      </div>
                    </div>
                    <div style="display: flex;align-items: center;" v-if="item.warningType==4">
                      <img src="~@/assets/kindergartenScreen/died.png" style="height:40px"/>
                      <div style="margin-left:20px;">
                        <div style="font-size:22px">用户跌倒(雷达)</div>
                        <div style="color:#A8A19A;margin-top:10px">{{item.createTime.replace('T',' ')}}</div>
                      </div>
                      <div style="position: absolute;right:40px">
                        <el-button type="text" style="font-size:23px;border-bottom:1px solid #45AAFF;color:#45AAFF" @click="ljcl(item)">立即处理</el-button>
                      </div>
                    </div>
              
                  

                  </div>
                </div>
                <div style="width:100%;height:100%;display: flex;margin-top:30px;position: relative;">
                 <div style="width:29%;">
                 <div style="color:#A9A9A9;font-size:24px;">年龄</div>
                 <div style="color:#000;font-size:26px;margin-top:20px;font-weight:700">{{ userPatient.patientAge}}岁</div>
                </div>
                 <div style="width:1px;height:65px;background:#D7D7D7;position: relative;left:-70px;"></div>
                 <div style="width:29%;">
                  <div style="color:#A9A9A9;font-size:24px;">性别</div>
                 <div style="color:#000;font-size:26px;margin-top:20px;font-weight:700">{{ userPatient.patientGender}}</div>
                </div>
                 <div style="width:1px;height:65px;background:#D7D7D7;position: relative;left:-70px;"></div>
                 <div style="width:39%;">
                  <div style="color:#A9A9A9;font-size:24px;">紧急联系人</div>
                 <div style="color:#000;font-size:26px;margin-top:20px;font-weight:700" v-for="(item,index) in userPatientArr" :key="index">
                  {{item.name }}  {{ item.phone }}
                  </div>
                </div>
                </div>
              </div>
            </div> 
           
          </div>
          <div style="width:100%;height:54%;display: flex;justify-content: center;align-items: center;margin-top:20px;">
            <div style="width:95%;height:95%;border-radius: 10px;">
                      <sleepCompent :sleepdeviceId="id"></sleepCompent>
            </div>
  
          </div>
        </div>
        <div style="width: 49%; height: 98%; margin-left: 2%; background: #f3f3f3;border-radius: 10px;">
           <sleepHis></sleepHis>
         
        </div>
      </div>
      <el-dialog
          title="异常处理"
          :visible.sync="dialogVisible"
          width="40%"
          :append-to-body="true">
          <img :src="warmingOjb.warningInfo" v-if="warmingOjb.warningType==3" style='width:400px;'>
          <div v-else-if="warmingOjb.warningType==4"></div>
          <div v-else style="font-size:30px;">
            {{ warmingOjb.warningInfo }} 次/分
          </div>
          <el-input
            type="textarea"
            :autosize="{ minRows: 6, maxRows: 10}"
            placeholder="请填写处理意见"
            v-model="warmingOjb.resolveOpnion"
            style="margin-top:40px;">
          </el-input>
          <span slot="footer" class="dialog-footer">
            <el-button @click="dialogVisible = false">取 消</el-button>
            <el-button type="primary" @click="Saveyj">确 定</el-button>
          </span>
        </el-dialog>
    </div>
  </v-scale-screen>
</template>

<script>
import sleepCompent from '../sleepCompent.vue'
import sleepHis from './sleepHis.vue'
import {
  userWarning,
  bedBedinfo,
  environmentGet,
  UserWarning
} from "@/api/login";
export default {
  data() {
    return {
      textarea: "",
      heart:0,
      breath:0,
      id:'',
      userName:'',
      bedId:'',
      warminglist:[],
      imgUrl:'',
      dialogVisible:false,
      userPatient:{
        inTime:''
      },
      userPatientArr:[],
      environmentId:'',
      envData:{},
      timer4:null,
      warmingOjb:{
        id:'',
        resolveOpnion:'',
        warningInfo:''
      },
      userId:'',
      user:{}
    };
  },
  methods: {
    openwenjuan() {
      this.$refs.chat.openwenjuan();
    },
    styleExternalIcon(item) {
      if(item.warningType==1||item.warningType==2){
        return {
          'background':'#F1F7F8'
        }
      }else{

        return {
          'background':'#FDE8EF'
        }
      }
    },
    getWebsocket(){
       if(!this.id){return}
       var _this = this; 
        _this.ws = new WebSocket(`ws://124.222.15.162:8888/ws/health/${_this.id}`);

        // 连接成功时触发
        _this.ws.onopen = function (item) {
          // console.log(item)
          console.log("链接成功");
        };
        // 连接失败时触发
        _this.ws.onerror = function () {
          console.log("链接失败");
        };
        // 发送数据
        // ws.send(); // 向服务端发送请求

        // 接收消息时触发
        _this.ws.onmessage = function (MessagEvent) {
          // console.log(MessagEvent)

          if (MessagEvent && MessagEvent.data) {
            let msg = JSON.parse(MessagEvent.data)
            _this.breath = msg.breath
            _this.heart = msg.heart
          }
          _this.$forceUpdate()
        };
        // 连接关闭的回调函数
        _this.ws.onclose = function () {};
    },
    closeWebsocket(){
      this.ws.close()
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
    back1(){
      this.$router.push('/IntelligentCare')
    },
    ljcl(item){
      console.log(item)
      this.warmingOjb.warningType = item.warningType
      this.warmingOjb.warningInfo = item.warningInfo
      this.warmingOjb.id = item.id
      this.warmingOjb.resolveOpnion = '' 
      this.dialogVisible = true
    },
    getWarming(){
      userWarning({id:this.bedId,userId:this.userId}).then(res=>{
         this.warminglist = res.data.records
         this.warminglist.forEach(item=>{
           if(item.warningInfo.length==91&!this.imgUrl){
            this.imgUrl = item.warningInfo
           }
         })
      })
    },
    getBed(){
      bedBedinfo({id:this.bedId}).then(res=>{
        this.environmentId = res.data.environmentId
        this.userPatient = res.data.patientDto
        this.userPatient.inTime = res.data.inTime
        this.userPatientArr = JSON.parse(this.userPatient.contacts)
        this.getEnv()
        this.timer4 = setInterval(() => {
            this.getEnv();
          }, 30000);
      })
    },
    Saveyj(){
      UserWarning(this.warmingOjb).then(res=>{
        this.dialogVisible = false
          this.$modal.msgSuccess("处理成功");
          this.getWarming()
        })
    },
    getEnv(){
      environmentGet({id:this.environmentId}).then(res=>{
        this.envData = res.data
        console.log(res)
      })
    }
  },
  components: {
    sleepCompent,
    sleepHis
  },
  mounted(){
    if(this.$store.getters.name){
     this.user = this.$store.getters
    }else{
      this.$router.push('/caregiverLogin')
    }
    this.id = this.$route.query.id
    this.userName = this.$route.query.name
    this.bedId = this.$route.query.bedId
    this.userId = this.$route.query.userId
    // this.getWebsocket()
    this.getWarming()
    this.getBed()
  },
  beforeDestroy(){
    this.closeWebsocket()
    clearInterval(this.timer4);
    this.timer4 = null;
  }
};
</script>
<style scoped>
.el-input__inner::placeholder,
.el-textarea__inner::placeholder {
  font-family: "yahei" !important;
  font-size: 24px;
}
.el-textarea__inner {
  font-family: "yahei" !important;
}
</style>
<style lang="scss" scoped>
*{
  font-family:'等线' !important
}

.chat-box {
  width: 100%;
  height: 100%;
  position: relative;
  background: url("~@/assets/kindergartenScreen/khbg.png") no-repeat;
  background-size: 100% 100%;
  .title {
    width: 100%;
    height: 120px;
    background: rgba(255, 255, 255, 0.5);
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 66px;
    color: #fff;
    font-weight: 700;
    font-family: "pingfang";
    position: relative;
  }
}
</style>

<template>
  <section class="container11">
    <div class="leftrange">
      <img src="../assets/home/backhome.png" style="cursor:pointer;position:relative;z-index:999" @click="backhome" v-if="$route.query.back=='1'">
    </div>
    <div class="title1">
      <img src="../assets/bedroom/title.png" style="width:100%;height:auto"  />
      
      <iframe
        scrolling="no"
        src="https://tianqiapi.com/api.php?style=tx&skin=banana&fontsize=22&color=fff&city=温州"
        frameborder="0"
        width="100%"
        height="30"
        allowtransparency="true"
        style="    position: absolute;
                    right: 30px;
                    top: 30%;
                    width: 20%;
                    color:#fff
                }"
      ></iframe>
    </div>
    <div class="divbtm">
      <div class="leftcontainer">
        <div class="lefttop">
          <div class="commontitle">
            <img
              src="../assets/bedroom/commonicon.png"
              style="width:6%;height:auto"
            />
            <img
              src="../assets/bedroom/jcsbtitle.png"
              style="width:50%;height:auto;margin-left:2%;"
            />
          </div>
          <div class="bottom">
            <div class="templbox">
              <div class="smallbox">
                <div class="headbox">
                  <img src="../assets/bedroom/twicon.png" alt="" />
                  <div style="font-size:1.6em;color:#fff;margin-left:3%;">
                    体温
                  </div>
                </div>
                <div class="bottombox">
                  <div style="font-size:3em" class="boxText1" v-if="!userinfo.Heart">0</div>
                  <div style="font-size:3em" class="boxText1" v-else>36.7</div>
                  <div
                    class="boxText2"
                    style="font-size:1.8em;margin-left:3%;font-family:'yahei' !important"
                  >
                    ℃
                  </div>
                </div>
              </div>
              <div class="smallbox" style="margin-left:2%;">
                <div class="headbox">
                  <img src="../assets/bedroom/mb.png" alt="" />
                  <div style="font-size:1.6em;color:#fff;margin-left:3%;">
                    脉搏
                  </div>
                </div>
                <div class="bottombox">
                  <div style="font-size:3em" class="boxText1">{{userinfo.Heart}}</div>
                  <div
                  class="boxText2"
                    style="font-size:1.8em;margin-left:3%;font-family:'yahei' !important"
                  >
                    次/分
                  </div>
                </div>
              </div>
              
            </div>
            <div class="bloodbox">
              <div class="smallbox" >
                <div class="headbox">
                  <img src="../assets/bedroom/xyicon.png" alt="">
                  <div style="font-size:1.6em;color:#fff;margin-left:3%;">血压</div>
                </div>
                <div class="bottombox">
                  <div style="font-size:3em">{{userinfo.Sys}}/{{userinfo.Dbp}}</div>
                  <div style="font-size:1.8em;margin-left:3%;font-family:'yahei' !important">mmHg</div>
                </div>
              </div>
              <!-- <div class="smallbox">
                <div class="headbox">
                  <img src="../assets/bedroom/qxqdicon.png" alt="" />
                  <div style="font-size:1.6em;color:#fff;margin-left:3%;">
                    情绪强度
                   
                  </div>
                </div>
                <div class="bottombox">
                  <div style="font-size:3em">
                    <el-popover
                        placement="top-start"
                        width="600"
                        trigger="hover"
                        content="1-299表示情绪强度微弱、平静。300-699表示情绪强度强烈、爆发。799-1000表示情绪强度急速、高度紧张">
                        <div slot="reference" class="boxText1">245</div>
                      </el-popover>
                   
                  </div>
                </div>
              </div> -->
              <div class="smallbox" style="margin-left:2%;">
                <div class="headbox">
                  <img src="../assets/bedroom/xyaicon.png" alt="" />
                  <div style="font-size:1.6em;color:#fff;margin-left:3%;">
                    血氧浓度
                  </div>
                </div>
                <div class="bottombox">
                  <div style="font-size:3em" class="boxText1">{{userinfo.Spo2}}</div>
                  <div
                  class="boxText2"
                    style="font-size:1.8em;margin-left:3%;font-family:'yahei' !important"
                  >
                    %
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="leftcenter">
          <div class="commontitle">
            <img
              src="../assets/bedroom/commonicon.png"
              style="width:6%;height:auto"
            />
            <img
              src="../assets/bedroom/fjcltitle.png"
              style="width:44.6%;height:auto;margin-left:2%;"
            />
          </div>
          <div class="centerbottom">
            <div class="topinfo">
              <div class="smalldiv">
                <div class="lcenterbox">
                  <div style="font-size:2em;color:#fff" class="boxText">人员活动状态</div>
                </div>
                <div class="btmbox">
                  <div
                    style="color:#29DBE1;font-size:2.7em"
                    v-if="cbwifi[0].value == 'presence'"
                    class="boxText1"
                  >
                    有人
                  </div>
                  <div
                    style="color:#29DBE1;font-size:2.7em"
                    v-if="cbwifi[0].value != 'presence'"
                    class="boxText1"
                  >
                    无人
                  </div>
                </div>
              </div>
              <div class="smalldiv" style="margin-left:3%;">
                <div class="lcenterbox">
                  <div style="font-size:2em;color:#fff" class="boxText">心率</div>
                </div>
                <div class="btmbox">
                  <div style="color:#29DBE1;font-size:3.3em" class="boxText1">
                    {{ cbwifi[5].value }}
                  </div>
                  <div style="color:#29DBE1;font-size:1.8em;margin-left:3%;" class="boxText2">
                    次/分
                  </div>
                </div>
              </div>
            </div>
            <div class="bottominfo">
              <div class="smalldiv">
                <div class="lcenterbox">
                  <div style="font-size:2em;color:#fff" class="boxText">人员活跃度</div>
                </div>
                <div class="btmbox">
                  <div style="color:#29DBE1;font-size:3.3em" class="boxText1">
                    {{ cbwifi[8].value }}
                  </div>
                </div>
              </div>
              <div class="smalldiv" style="margin-left:3%;">
                <div class="lcenterbox">
                  <div style="font-size:2em;color:#fff" class="boxText">呼吸监测</div>
                </div>
                <div class="btmbox">
                  <div style="color:#29DBE1;font-size:3.3em" class="boxText1">
                    {{ cbwifi[6].value }}
                  </div>
                  <div style="color:#29DBE1;font-size:1.8em;margin-left:3%;" class="boxText2">
                    次/分
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="leftbottom">
          <div class="commontitle">
            <img
              src="../assets/bedroom/commonicon.png"
              style="width:6%;height:auto"
            />
            <img
              src="../assets/bedroom/smjctitle.png"
              style="width:33.6%;height:auto;margin-left:2%;"
            />
          </div>
          <div class="bottom">
            <div class="templbox">
              <div class="smallbox">
                <div class="headbox">
                  <img src="../assets/bedroom/bedicon.png" alt="" />
                  <div style="font-size:1.5em;color:#fff;margin-left:3%;">
                    睡眠评分
                  </div>
                </div>
                <div class="bottombox">
                  <div style="font-size:3em" class="boxText1">95</div>
                  <div
                  class="boxText2"
                    style="font-size:1.8em;margin-left:3%;font-family;:'yahei' !important"
                  >
                    分
                  </div>
                </div>
              </div>
              <div class="smallbox" style="margin-left:2%;">
                <div class="headbox">
                  <img src="../assets/bedroom/jcicon.png" alt="" />
                  <div style="font-size:1.6em;color:#fff;margin-left:3%;">
                    离床监测
                  </div>
                </div>
                <div class="bottombox">
                  <div style="font-size:3em" class="boxText1">离床</div>
                </div>
              </div>
              <div class="smallbox" style="margin-left:2%;">
                <div class="headbox">
                  <img src="../assets/bedroom/l3icon.png" alt="" />
                  <div style="font-size:1.6em;color:#fff;margin-left:3%;">
                    深睡时长
                  </div>
                </div>
                <div class="bottombox">
                  <div style="font-size:3em" class="boxText1">0</div>
                  <div
                  class="boxText2"
                    style="font-size:1.8em;margin-left:3%;font-family;:'yahei' !important"
                  >
                    h
                  </div>
                </div>
              </div>
            </div>
            <div class="bloodbox">
              <div class="smallbox" >
                <div class="headbox">
                  <img src="../assets/bedroom/hxlicon.png" alt="" />
                  <div style="font-size:1.6em;color:#fff;margin-left:3%;">
                    平均呼吸
                  </div>
                </div>
                <div class="bottombox">
                  <div style="font-size:3em" class="boxText1">0</div>
                  <div
                  class="boxText2"
                    style="font-size:1.8em;margin-left:3%;font-family;:'yahei' !important"
                  >
                    次/分
                  </div>
                </div>
              </div>
              <div class="smallbox" style="margin-left:2%;">
                <div class="headbox">
                  <img src="../assets/bedroom/l6icon.png" alt="" />
                  <div style="font-size:1.6em;color:#fff;margin-left:3%;">
                    翻身次数
                  </div>
                </div>
                <div class="bottombox">
                  <div style="font-size:3em" class="boxText1">0</div>
                  <div
                  class="boxText2"
                    style="font-size:1.8em;margin-left:3%;font-family;:'yahei' !important"
                  >
                    次/分
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      <div class="centercontainer">
        <img
          src="../assets/bedroom/centertz.png"
          style="width:80%;height:auto;position:absolute;bottom:12%;left:10%;"
        />
        <div
          style="width:30%;height:auto;position:absolute;bottom:8.5%;left:35%;cursor: pointer;"
          @click="healthsuggest"
        >
          <img src="../assets/bedroom/aidoctor.png" style="width:100%;" />
          <div
            style="position:absolute;color:#fff;bottom:12%;left:28%;font-size:1.7em"
            
           
          >
            AI助手
          </div>
        </div>
        <div class="videocontainer">
          <div
            style="width: 130%;
                                      display: flex;
                                      justify-content: center;
                                      align-items: center;
                                       border-radius: 10px;
                                       overflow: hidden;margin-left:-9%;border-radius: 50%;"
                                       :style="{ height: divHeight}"
                                       ref="aaa"
          >
            <video
              ref="videoPlayer"
              id="videoPlayer"
              class="video"
              style="object-fit:fill;border-radius: 50%;"
              width="100%;"
              autoplay
              loop
              muted
              
              src="./videoplay.mp4"
            ></video>
          </div>
        </div>
        <img
          src="../assets/bedroom/jiazaizhong.png"
          v-if="loading"
          style="width:36%;height:auto;position:absolute;bottom:10.5%;right:-3%;cursor: pointer;;"
        />
        <div style="position: absolute;
            bottom: 3.5%;
            color: #fff;
            font-size: 2em;
            right: 1%;
        }" v-if="percentage==99">加载中...</div>
        <el-progress
          :text-inside="true"
          :stroke-width="24"
          :show-text="true"
          :percentage="percentage"
          style="color:#fff;position: absolute;bottom:-1.5%;width:100%;height:40px;"
          class="progress"
        ></el-progress>
      </div>
      <div class="rightcontainer">
        <div class="commontitle2">
          <img
            src="../assets/bedroom/commonicon.png"
            style="width:6%;height:auto"
          />
          <img
            src="../assets/bedroom/ai.png"
            style="width:17.6%;height:auto;margin-left:2%;"
          />
        </div>
        <div class="contact">
          <div class="contactbox">
            <div class="searchbox">
              <textarea class="inputs" v-model="inputMsg" @keyup.enter="sendText"  ref="inputNameCardN"/>
              <div class="send boxinput" @click="sendText">
                
                <img src="../assets/bedroom/queren.png" alt="" />
              </div>
            </div>
            <div class="overflowbox" ref="chatContent">
              <div class="chat-wrapper" v-for="item in chatList" :key="item.id">
                <div class="chat-friend" v-if="item.uid !== '1001'">
                  <div class="chat-text" v-if="item.chatType == 0" style="padding-bottom:33px;">
                    {{ item.msg }}
                    <img src="../assets/bedroom/copy.png" style="width:28px;height:auto;cursor: pointer;position: absolute;right:5%;bottom:5%;" @click="copy(item)">
                  </div>
                  <div class="chat-img" v-if="item.chatType == 1">
                    <img
                      :src="item.msg"
                      alt="表情"
                      v-if="item.extend.imgType == 1"
                      style="width: 100px; height: 100px"
                    />
                    <el-image
                      :src="item.msg"
                      :preview-src-list="srcImgList"
                      v-else
                    >
                    </el-image>
                  </div>
                  <div class="chat-img" v-if="item.chatType == 2">
                    <div class="word-file">
                      <FileCard
                        :fileType="item.extend.fileType"
                        :file="item.msg"
                      ></FileCard>
                    </div>
                  </div>
                  <div class="info-time">
                    <img :src="item.headImg" alt="" />
                    <span>{{ item.name }}</span>
                    <span>{{ item.time }}</span>
                    <!-- <el-button type="primary" size="mini" style="margin-left:30px" @click="copy(item)">复制</el-button> -->
                  </div>
                </div>
                <div class="chat-me" v-else>
                  <div class="chat-text" v-if="item.chatType == 0">
                    {{ item.msg }}
                  </div>
                  <div class="chat-img" v-if="item.chatType == 1">
                    <img
                      :src="item.msg"
                      alt="表情"
                      v-if="item.extend.imgType == 1"
                      style="width: 100px; height: 100px"
                    />
                    <el-image
                      style="max-width: 300px; border-radius: 10px"
                      :src="item.msg"
                      :preview-src-list="srcImgList"
                      v-else
                    >
                    </el-image>
                    
                  </div>
                  <div class="chat-img" v-if="item.chatType == 2">
                    <div class="word-file">
                      <FileCard
                        :fileType="item.extend.fileType"
                        :file="item.msg"
                      ></FileCard>
                    </div>
                    
                  </div>
                  <div class="info-time">
                    <span>{{ item.name }}</span>
                    <span>{{ item.time }}</span>
                    <img :src="item.headImg" alt="" />
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="warningbox" v-if="showwarming">
       <img src="../assets/bedroom/warm.gif" style="height:70px;width:auto">
       <span style="color:#F5706C;font-size:15px;margin-top:30px;">警告!!! 有人在2023年6月16日10:37在109卧室跌倒</span>
       <img src="../assets/bedroom/close.png" style="height:30px;width:auto;position: absolute;top:1px;right:10px;cursor: pointer;" @click="closeWarming">
       <!-- <i class="el-icon-circle-close" style="font-size:20px;position: absolute;top:1px;right:10px;cursor: pointer;font-family: Arial, Helvetica, sans-serif; !important" @click="closeWarming"></i> -->
    </div>
  </section>
</template>

<script>
// import { EventSourcePolyfill } from "event-source-polyfill";
import {getDeviceDtl} from '@/api/login'
import Speech from 'speak-tts'
export default {
  name: "",
  data() {
    return {
      postUrl:
      "https://service-8x8ys54m-1316092519.usw.apigw.tencentcs.com/release/chat",
      postUrl1: "http://172.16.22.36:8080/chatWithStream",
      percentage: 0,
      es: null,
      aaa: false,
      typingTexts: [],
      refreshKey: 0,
      text: "",
      chatList: [],
      speech:null,
      deviceinfo: {},
      cbwifi: [
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
        {},
      ],
      devicecd: 0,
      ccc: 0,
      timer1: null,
      timer2: null,
      showgif: true,
      titlecenter: "",
      testnum: 0,
      loading: false,
      inputMsg: "",
      flag: true,
      timer3:null,
      divHeight:0,
      showwarming:true,
      userinfo:{
        Dbp: 0,
        Heart: 0,
        Spo2: 0,
        Sys: 0,
      },
      userId:'',
      chatId:'',
    };
  },
  watch: {
   
  },
  mounted() {
    this.userId = 10000;
    this.chatId =this.userId.toString() + new Date().getTime().toString();
    
    this.getData();
    this.timer1 = setInterval(() => {
      this.getData();
    }, 1000);
    this.getwebSocket()
    // this.$refs.inputNameCardN.focus()
    this.divHeight =window.getComputedStyle(this.$refs.aaa).width

  },
  beforeDestroy() {
    clearInterval(this.timer1);
    this.timer1 = null;
    clearInterval(this.timer2);
    this.timer2 = null;
  },
  methods: {
    sendText() {
      this.cancelMsg();
      
      if (!this.flag) {
        return this.$message({
          message: "一次只能回答一个问题哦~",
          type: "warning",
        });
      }
      if (!this.inputMsg) {
        return this.$message({
          message: "消息不能为空哦~",
          type: "warning",
        });
      }
      this.percentage = 0
      this.timer3 = setInterval(() => {
        this.percenTageChange();
      }, 100);
      this.flag = false;
      if (this.inputMsg) {
        let chatMsg = {
          headImg: require("../assets/bedroom/xiaobai.jpg"),
          name: "User",
          time: this.getTime(),
          msg: this.inputMsg,
          chatType: 0, //信息类型，0文字，1图片
          uid: "1001", //uid
        };
        this.sendMsg(chatMsg);
        // this.getEventSourcePolyfill(this.inputMsg); 这个长链接，先改成调用chat
        this.getChatMsg(this.inputMsg); 
        this.inputMsg = "";
      } else {
        this.$message({
          message: "消息不能为空哦~",
          type: "warning",
        });
      }
    },
    speechInit(){
     this.speech = new Speech();
     this.speech.setLanguage('zh-CN');
     this.speech.init().then(()=>{
          console.log('语音播报初始化完成...')
        })
    },
    percenTageChange(){
      console.log(this.percentage)
      if(this.percentage == 99){
        clearInterval(this.timer3);
        this.timer3 = null;
        return 
      }
      this.percentage+=1
    },
      //语音播报
    speak(text){
      this.speech.speak({text:"text"}).then(()=>{
        console.log("播报完成...")
      })
    },
    closeWarming(){
      this.showwarming = false
    },
    getwebSocket(){
      var _this = this
        var ws = new WebSocket("ws://124.222.15.162:8088/ws")

        // 连接成功时触发
        ws.onopen = function(item) {
          // console.log(item)
           console.log('链接成功')
        }
        // 连接失败时触发
        ws.onerror = function() {
           console.log('链接失败')
            
        }
        // 发送数据
        // ws.send(); // 向服务端发送请求

        // 接收消息时触发
        ws.onmessage = function(MessagEvent) {
          if(MessagEvent&&MessagEvent.data){
            let msg  = JSON.parse(MessagEvent.data)
            _this.userinfo = msg
          }
            // if(msg.presenceTargetType){
            //   console.log(msg)
            // }
        }
        // 连接关闭的回调函数
        ws.onclose = function(){
         
        }
    },
    copy(item){
        var text = item.msg
        var oInput = document.createElement('input')
        oInput.value = text
        document.body.appendChild(oInput)
        oInput.select()
        document.execCommand('copy')
        oInput.remove()

        this.$message({
          message: '复制成功',
          type: 'success'
        });
    },
    getTime() {
      const dateTime = new Date();

      const year = dateTime.getFullYear();
      const month =
        dateTime.getMonth() + 1 > 9
          ? dateTime.getMonth() + 1
          : "0" + dateTime.getMonth();
      const day =
        dateTime.getDate() > 9 ? dateTime.getDate() : "0" + dateTime.getDate();

      const hour =
        dateTime.getHours() > 9
          ? dateTime.getHours()
          : "0" + dateTime.getHours();
      const minute =
        dateTime.getMinutes() > 9
          ? dateTime.getMinutes()
          : "0" + dateTime.getMinutes();
      const second =
        dateTime.getSeconds() > 9
          ? dateTime.getSeconds()
          : "0" + dateTime.getSeconds();

      return `${year}-${month}-${day} ${hour}:${minute}:${second}`;
    },
    //发送信息
    sendMsg(msgList) {
      this.chatList.push(msgList);

      this.scrollBottom();
      // this.$refs.inputNameCardN.focus()
    },
    getEventSourcePolyfill(msg) {
      var _this = this;
      this.es = new EventSourcePolyfill(
        this.postUrl + `?message=${encodeURIComponent(msg)}`,
        {}
      );

      this.es.onopen = function(event) {
        console.log("连接成功");
        _this.flag = true;
        _this.text = "";
        let chatMsg = {
          headImg: require("../assets/bedroom/xiaojin.jpg"),
          name: "AI助手",
          time: _this.getTime(),
          msg: _this.text,
          chatType: 0, //信息类型，0文字，1图片
          uid: "1002", //uid
          id: _this.chatList.length,
        };
        _this.sendMsg(chatMsg);
      };

      this.es.onmessage = function(event) {
        if (event.data == "DONE") {
          _this.es.close();
          _this.flag = true;
        } else {
          _this.text = _this.text + "" + event.data;
          _this.flag = false;
          _this.chatList[_this.chatList.length - 1].msg = _this.text;
          _this.scrollBottom();
        }
        // to to something…
      };

      this.es.onerror = function(error) {
        // 监听错误
        console.log("错误");
      };
    },
    getChatMsg(msg) {
      this.typingTexts = [""];
      this.aaa = false;
      this.$http.post(this.postUrl, { message: msg,userId:this.userId,chatId:this.chatId,chatType:0 }).then((res) => {
        this.flag = true;
        this.aaa = true;
        this.text = res.data;
        clearInterval(this.timer3);
        this.timer3 = null;
        this.percentage = 100
        this.typingTexts = [res.data];
        let chatMsg = {
          headImg: require("../assets/bedroom/xiaojin.jpg"),
          name: "AI助手",
          time: this.getTime(),
          msg:  this.text,
          chatType: 0, //信息类型，0文字，1图片
          uid: "1002", //uid
          id: this.chatList.length,
        };
        this.sendMsg(chatMsg);
        this.initSpeak(res.data);
        
      });
    },
    animation(obj, target, fn1) {
      // console.log(fn1);
      // fn是一个回调函数，在定时器结束的时候添加
      // 每次开定时器之前先清除掉定时器
      clearInterval(obj.timer);
      obj.timer = setInterval(function() {
        // 步长计算公式  越来越小
        // 步长取整
        var step = (target - obj.scrollTop) / 10;
        step = step > 0 ? Math.ceil(step) : Math.floor(step);
        if (obj.scrollTop >= target) {
          clearInterval(obj.timer);
          // 如果fn1存在，调用fn
          if (fn1) {
            fn1();
          }
        } else {
          // 每30毫秒就将新的值给obj.left
          obj.scrollTop = obj.scrollTop + step;
        }
      }, 10);
    },
    //获取窗口高度并滚动至最底层
    scrollBottom() {
      let _this = this;
      this.$nextTick(() => {
        const scrollDom = this.$refs.chatContent;
        _this.animation(
          scrollDom,
          scrollDom.scrollHeight - scrollDom.offsetHeight
        );
      });
    },
    initSpeak(message) {
      this.synth = window.speechSynthesis; // 启用文本
      const msg = new SpeechSynthesisUtterance();
      msg.text = message;
      msg.lang = "zh-CN"; // 使用的语言:中文
      msg.volume = 2; // 声音音量：1
      msg.rate = 1.6; // 语速：1
      msg.pitch = 1.3; // 音高：1
      this.synth.speak(msg); // 播放
    },
    cancelMsg() {
     console.log(this.synth)
      if (this.synth) {
        const msg = new SpeechSynthesisUtterance();
        msg.text = "";
        msg.lang = "zh-CN";
        this.synth.cancel(msg); // 取消该次语音播放
      }
    },
    async getData() {
      let deviceid;
      if(this.$route.query.back=='1'){
        deviceid = '6c7fb2958b1f28c16ccyyz'
      }else{
        deviceid = '6c61fcf54cefbdbc5akbez'
      }
      getDeviceDtl(deviceid).then((res) => {
          this.cbwifi = res
          // if (this.cbwifi[8].value == 0) {
          //   this.cbwifi = [
          //     { value: "presence" },
          //     {},
          //     {},
          //     {},
          //     { value: "normal" },
          //     { value: Math.floor(Math.random() * (83 - 78) + 78) },
          //     { value: Math.floor(Math.random() * (18 - 10) + 10) },
          //     {},
          //     { value: Math.floor(Math.random() * (10 - 1) + 1) },
          //     { value: "peaceful" },
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     { value: "none" },
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //     {},
          //   ];
          // }
        });
    },
    backhome(){
      this.$router.push('/portal')
    },
    healthsuggest() {
      if (!this.userinfo.Sys) {
        return this.$message({
          message: "请先测量完数据",
          type: "warning",
        });
      }
      // this.cancelMsg();
        let xl = Math.floor(Math.random() * (83 - 78) + 78);
        let template = Math.floor(Math.random() * (38 - 37) + 37);
        let xy = Math.floor(Math.random() * (96 - 95) + 96);
        let hx = Math.floor(Math.random() * (12 - 8) + 8);
        // let msg = `我的体温是（${template}℃），心率（${xl}），血氧饱和度(${xy}%)，呼吸频率（${hx}），给我点健康建议 `;
        let msg = `我的体温是（36.7℃），脈搏（${this.userinfo.Heart}次/分），血氧浓度${this.userinfo.Spo2}%，收缩压是${this.userinfo.Sys}mmHg，舒张压是${this.userinfo.Dbp}mmHg，给我点健康建议 `;
        this.inputMsg = msg
        this.sendText()
    },
  },
};
</script>
<style>
.el-progress-bar__innerText {
  color: #fff !important;
  font-size: 2em;
}

.el-progress-bar__outer {
  background: #3a7db9 !important;
  border: 1px solid #6ab1e3;
}

.el-progress-bar__inner {
  background: url("../assets/bedroom/jdtbg.png");
}
</style>
<style lang="scss" scoped>
*{
  font-family: "思源黑体" !important;
}
.container11 {
  width: 100%;
  height: 100%;
  background: url("../assets/bedroom/bedroomBgc.png") no-repeat;
  background-size: 100% 100%;
  overflow: hidden;
  position: relative;
  font-size:12px;
  .title1 {
    width: 100%;
    height: 11%;
    position: relative;
  }

  .divbtm {
    width: 100%;
    height: 87%;
    display: flex;
    flex-direction: inherit;

    .bottom {
      width: 100%;
      height: 79%;
      padding: 1% 0% 1% 0%;

      .templbox {
        width: 100%;
        height: 50%;
        padding: 0% 8% 0% 3%;
        display: flex;
        align-items: center;
      }

      .smallbox {
        width: 31%;
        height: 90%;
        background: rgba(35, 73, 131, 0.3);
        border-radius: 4px;
        color: #fff;

        .headbox {
          width: 100%;
          height: 45%;
          padding-left: 5%;
          display: flex;
          align-items: center;
        }

        .bottombox {
          width: 100%;
          height: 55%;
          display: flex;
          align-items: center;
          justify-content: center;
        }
      }

      .bloodbox {
        width: 100%;
        height: 50%;
        display: flex;
        padding: 0% 8% 0% 3%;
        align-items: center;
      }
    }

    .leftcontainer {
      width: 40%;
      height: 100%;

      .lefttop {
        width: 100%;
        height: 33%;
        background: url("../assets/bedroom/lefttop.png") no-repeat;
        background-size: 100% 100%;
        padding: 4.1% 3% 0% 3%;
      }

      .leftcenter {
        width: 100%;
        height: 33%;
        background: url("../assets/bedroom/leftcenter.png") no-repeat;
        background-size: 85% 100%;
        padding: 4.1% 3% 0% 3%;
      }

      .leftbottom {
        width: 100%;
        height: 34%;
        background: url("../assets/bedroom/leftbottom.png") no-repeat;
        background-size: 100% 100%;
        padding: 4.1% 3% 0% 3%;
      }
    }

    .centercontainer {
      width: 19%;
      height: 100%;
      position: relative;
    }

    .rightcontainer {
      width: 41%;
      height: 100%;
      background: url("../assets/bedroom/rightinfo.png") no-repeat;
      background-size: 100% 100%;

      // background: lightblue;
      .righttop {
        width: 100%;
        height: 46%;
        background: url("../assets/bedroom/righttop.png") no-repeat;
        background-size: 100% 100%;
        padding: 4.1% 3% 0% 18%;
      }

      .rightbottom {
        width: 100%;
        height: 54%;
        background: url("../assets/bedroom/rightbottom.png") no-repeat;
        background-size: 100% 100%;
        padding: 4.1% 3% 0% 34%;
      }
    }
  }

  .commontitle {
    width: 100%;
    height: 20%;
    display: flex;
    align-items: center;
    padding-left: 5%;
    position: relative;
    top: 1.5%;
  }

  .commontitle1 {
    width: 100%;
    height: 16%;
    display: flex;
    align-items: center;
    padding-left: 5%;
    position: relative;
    top: -0.2%;
  }

  .commontitle2 {
    width: 100%;
    height: 14%;
    display: flex;
    align-items: center;
    padding-left: 19%;
    position: relative;
  }

  .centerbottom {
    width: 83%;
    height: 79%;
    padding: 1% 0% 1% 3%;

    .topinfo {
      width: 100%;
      height: 50%;
      display: flex;
      padding-top: 1%;
    }

    .bottominfo {
      width: 100%;
      height: 50%;
      display: flex;
      padding-top: 1%;
    }

    .smalldiv {
      width: 45%;
      height: 100%;
      background: url("../assets/bedroom/circlebg.png") no-repeat;
      background-size: 100% 100%;
    }

    .lcenterbox {
      width: 100%;
      height: 45%;
      display: flex;
      justify-content: center;
      align-items: center;
    }

    .btmbox {
      width: 100%;
      height: 55%;
      padding-left: 10%;
      display: flex;
      align-items: center;
    }
  }

  .video {
    
  }

  .containertext {
    font-size: 21px;
    color: #fff;
    padding: 0 20px;
    height: 81%;
    overflow-y: scroll;
    width: 123%;
    margin-left: -24%;
  }
}

.typing {
  height: 100%;
}

.videocontainer {
  position: absolute;
  top: 20%;
  width:90%;
  height:64%;
}

.contact {
  width: 100%;
  height: 85%;
  padding: 0 5% 0 20%;
  margin-top: -3%;
}

.contactbox {
  width: 100%;
  height: 96%;
  position: relative;

  .searchbox {
    position: absolute;
    bottom: 2%;
    width: 100%;
    height: 50px;
    display: flex;
  }

  .overflowbox {
    width: 100%;
    height: 90%;
    overflow-y: scroll;
  }
}

.boxinput {
  width: 50px;
  height: 50px;
  background-color: rgb(66, 70, 86);
  border-radius: 15px;
  border: 1px solid rgb(80, 85, 103);
  position: relative;
  cursor: pointer;
  margin-left: 20px;
  margin-top:5%;
  img {
    width: 30px;
    height: 30px;
    position: absolute;
    left: 50%;
    top: 50%;
    transform: translate(-50%, -50%);
  }
}

.send {
  background-color: rgb(29, 144, 245);
  border: 0;
  transition: 0.3s;
  box-shadow: 0px 0px 5px 0px rgba(0, 136, 255);

  &:hover {
    box-shadow: 0px 0px 10px 0px rgba(0, 136, 255);
  }
}
.inputs {
  width: 90%;
  height: 100px;
  background-color: rgb(66, 70, 86);
  border-radius: 15px;
  border: 2px solid rgb(34, 135, 225);
  padding: 10px;
  box-sizing: border-box;
  transition: 0.2s;
  font-size: 20px;
  color: #fff;
  font-weight: 100;
  margin-left: -40px;

  &:focus {
    outline: none;
  }
}
.chat-wrapper {
  position: relative;
  word-break: break-all;
  .chat-friend {
    width: 100%;
    float: left;
    margin-bottom: 20px;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    align-items: flex-start;
    position: relative;
    .chat-text {
      max-width: 80%;
      padding: 20px;
      border-radius: 20px 20px 20px 5px;
      background-color: #374675;
      position: relative;
      color: #fff;
      font-size:15px;
      &:hover {
        background-color: #374675;
      }
    }
    .chat-img {
      img {
        width: 100px;
        height: 100px;
      }
    }
    .info-time {
      margin: 10px 0;
      color: #fff;
      font-size: 14px;
      img {
        width: 30px;
        height: 30px;
        border-radius: 50%;
        vertical-align: middle;
        margin-right: 10px;
      }
      span:last-child {
        color: #fff;
        margin-left: 10px;
        vertical-align: middle;
      }
    }
  }
  .chat-me {
    width: 100%;
    float: right;
    margin-bottom: 20px;
    position: relative;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    align-items: flex-end;
    .chat-text {
      float: right;
      max-width: 90%;
      padding: 20px;
      border-radius: 20px 20px 5px 20px;
      background-color: #374675;
      position: relative;
      color: #fff;
      font-size:15px;
      right:2%;
      &:hover {
        background-color: #374675;
      }
    }
    .chat-img {
      img {
        max-width: 300px;
        max-height: 200px;
        border-radius: 10px;
      }
    }
    .info-time {
      margin: 10px 0;
      color: #fff;
      font-size: 14px;
      display: flex;
      justify-content: flex-end;

      img {
        width: 30px;
        height: 30px;
        border-radius: 50%;
        vertical-align: middle;
        margin-left: 10px;
      }
      span {
        line-height: 30px;
      }
      span:first-child {
        color: #fff;
        margin-right: 10px;
        vertical-align: middle;
      }
    }
  }
}
.leftrange {
  height: 100%;
  position: absolute;
  left: 1%;
  top: 2%;
  color: #75deef;
  font-size: 28px;
}
.warningbox{
  width:17%;
  height:80px;
  background: #FEF0F0;
  border-radius: 10px;
  position: fixed;
  top:14%;
  left:41.4%;
  border:1px solid #FDE2E2;
  display:flex;
}
</style>
<style>
@media (min-width: 2500px) {
  .headbox{
    font-size:23px;
  }
  .boxText{
    font-size:37px !important;
  }
  .boxText1{
    font-size:47px !important;
  }
  .boxText2{
    font-size:30px !important;
  }
  .boxinput{
    width:100px !important;
    height:100px !important;
    margin-top:0% !important
  }
  .boxinput img{
    width:50px !important;
    height:50px !important;
  }
  .progress{
    bottom:-0.5% !important
  }
  .chat-text{
    font-size:27px !important;
  }
  .info-time{
    font-size:23px !important
  }
}
</style>
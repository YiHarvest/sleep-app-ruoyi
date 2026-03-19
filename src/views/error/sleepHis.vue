<template>
   <section class="maincontainer">
       <div class="head">
         <div style="font-weight:700;font-size:26px;">睡眠报告</div>
         <div style="margin-top:20px;">
          <el-date-picker
            v-model="value1"
            type="date"
            placeholder="选择日期"
            format="yyyy-MM-dd"
            value-format="yyyy-MM-dd">
          </el-date-picker>
         </div>
         <div style="float:right;margin-top:-36px;margin-right:40px;">
          <el-button type="primary" icon="el-icon-download" >导出</el-button>
         </div>
       </div>
       <div class="centerbox">
        <div style="display:flex;align-items: center;
            justify-content: space-between;padding-right:50px;">
          <div style="display:flex">
           <div>姓名:</div>
           <div>张威廷</div>
         </div>

         <div style="display:flex;">
           <div>性别:</div>
           <div>男</div>
         </div>

         <div style="display:flex;">
           <div>年龄:</div>
           <div>58</div>
         </div>

         <div style="display:flex;">
           <div>入院时间:</div>
           <div>2024.10.13</div>
         </div>
        </div>
        <div style="display:flex;align-items: center;
            justify-content: space-between;padding-right:50px;margin-top:20px;">
          <div style="display:flex">
           <div>住址:</div>
           <div>浙江省温州市龙湾区永中街道33号</div>
         </div>
        </div>

        <div style="display:flex;align-items: center;
            justify-content: space-between;padding-right:50px;margin-top:20px;">
          <div style="display:flex">
           <div>联系电话:</div>
           <div>15555666889</div>
         </div>
        </div>

        <div style="display:flex;align-items: center;
            justify-content: space-between;padding-right:50px;margin-top:20px;">
          <div style="display:flex">
           <div>基础疾病:</div>
           <div>慢性支气管炎、骨质疏松症</div>
         </div>
        </div>

       </div>
       <div class="centerbox1">
         <div  style="display:flex;align-items: center;">
            <div style="width:6px;height:22px;background: #FF5E5E;margin-right:10px;"></div>
            <div style="font-weight:500;font-size:22px;">报警记录:</div>
         </div>
         <div style="width:100%;height:80%;margin-top:20px;padding-right:50px;padding-top:10px;overflow-x: hidden;overflow-y: scroll;">
           <div style="display: flex;align-items: center; justify-content: space-between;">
              <div>1、用户跌倒报警</div>
              <div style="color:#C0C0C0">2024.9.24 23.15</div>
              <div style="color:#24A6F0">已处理</div>
           </div>
         </div>
       </div>
       <div class="centerbox2">
        <div  style="display:flex;align-items: center;">
            <div style="width:6px;height:22px;background: #FEC12E;margin-right:10px;"></div>
            <div style="font-weight:500;font-size:22px;">异常记录:</div>
         </div>
         <div style="width:100%;height:80%;margin-top:20px;padding-right:50px;padding-top:10px;overflow-x: hidden;overflow-y: scroll;">
           <div style="display: flex;align-items: center; justify-content: space-between;">
              <div>1、用户平均呼吸心率80次/分钟</div>
              <div style="color:#C0C0C0">2024.10.24 23.12</div>
              <div style="color:#24A6F0">已处理</div>
           </div>
           <div style="display: flex;align-items: center; justify-content: space-between;margin-top:10px;">
              <div>2、呼吸暂停次数超过3次</div>
              <div style="color:#C0C0C0">2024.10.24 23.12</div>
              <div style="color:#24A6F0">已处理</div>
           </div>
         </div>
       </div>
       <div class="centerbox3">
        <div  style="display:flex;align-items: center;">
            <div style="width:6px;height:22px;background: #2CADFF;margin-right:10px;"></div>
            <div style="font-weight:500;font-size:22px;">睡眠记录:</div>
         </div>
         <div style="width:100%;height:100%;padding:20px 0;">
            <div style="width:100%;height:19.5%;display: flex;flex-wrap: wrap;padding:10px 5px;">
             <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/time.png" style="width:20px"/>
                  <div style="color:#999999;font-size:22px;margin-left:10px;">上床时间</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">10:37</div>
            </div>
            <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/time.png" style="width:20px"/>
                  <div style="color:#999999;font-size:22px;margin-left:10px;">起床时间</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">7:00</div>
            </div>
            <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/time.png" style="width:20px"/>
                  <div style="color:#999999;font-size:22px;margin-left:10px;">在床时间</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:22px;">8小时30分钟</div>
            </div>
            <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/time.png" style="width:20px"/>
                  <div style="color:#999999;font-size:22px;margin-left:10px;">入睡时间</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">11:24</div>
            </div>
            </div>
            <!-- --------------------------------------------- -->
            <div style="width:100%;height:19.5%;display: flex;flex-wrap: wrap;padding:10px 5px;">
             <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/time.png" style="width:20px"/>
                  <div style="color:#999999;font-size:22px;margin-left:10px;">入睡时间</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">47分钟</div>
            </div>
            <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/time.png" style="width:20px"/>
                  <div style="color:#999999;font-size:22px;margin-left:10px;">清醒时间</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">68分钟</div>
            </div>
            <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/time.png" style="width:20px"/>
                  <div style="color:#999999;font-size:22px;margin-left:10px;">浅睡眠时间</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">262分钟</div>
            </div>
            <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/time.png" style="width:20px"/>
                  <div style="color:#999999;font-size:22px;margin-left:10px;">深睡眠时间</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">96分钟</div>
            </div>
            </div>
               <!-- --------------------------------------------- -->
               <div style="width:100%;height:19.5%;display: flex;flex-wrap: wrap;padding:10px 5px;">
             <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/rem.png" style="width:20px"/>
                  <div style="color:#999999;font-size:22px;margin-left:10px;">REM睡眠时间</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">98分钟</div>
            </div>
            <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/time.png" style="width:20px"/>
                  <div style="color:#999999;font-size:22px;margin-left:10px;">睡眠效率</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">91%</div>
            </div>
            <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/huxi.png" style="width:20px"/>
                  <div style="color:#999999;font-size:18px;margin-left:10px;">清醒时平均呼吸</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">16次/分</div>
            </div>
            <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/心率.png" style="width:20px"/>
                  <div style="color:#999999;font-size:18px;margin-left:10px;">清醒时平均心率</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">75次/分</div>
            </div>
            </div>

               <!-- --------------------------------------------- -->
               <div style="width:100%;height:19.5%;display: flex;flex-wrap: wrap;padding:10px 5px;">
             <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/huxi.png" style="width:20px"/>
                  <div style="color:#999999;font-size:18px;margin-left:10px;">入睡时平均呼吸</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">14次/分</div>
            </div>
            <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/心率.png" style="width:20px"/>
                  <div style="color:#999999;font-size:18px;margin-left:10px;">入睡时平均心率</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">61次/分</div>
            </div>
            <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/呼吸数据.png" style="width:20px"/>
                  <div style="color:#999999;font-size:18px;margin-left:10px;">呼吸暂停(AHI)</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">2次</div>
            </div>
            <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/dahan.png" style="width:20px"/>
                  <div style="color:#999999;font-size:22px;margin-left:10px;">打鼾次数</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">116次</div>
            </div>
            </div>

               <!-- --------------------------------------------- -->
               <div style="width:100%;height:20.5%;display: flex;flex-wrap: wrap;padding:10px 5px;">
             <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/翻身.png" style="width:20px"/>
                  <div style="color:#999999;font-size:22px;margin-left:10px;">体动次数</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">63次</div>
            </div>
            <div style="width:25%;height:50%;padding:10px 20px;">
               <div style="display: flex;align-items: center">
                  <img src="~@/assets/kindergartenScreen/起床.png" style="width:20px"/>
                  <div style="color:#999999;font-size:22px;margin-left:10px;">夜起次数</div>
                </div>
                <div style="margin:12px 0px 0px 30px;font-weight:700;font-size:24px;">1次</div>
            </div>
            </div>
          </div>
       </div>
       <div class="centerbox4">
        <div  style="display:flex;align-items: center;">
            <div style="width:6px;height:22px;background: #2CADFF;margin-right:10px;"></div>
            <div style="font-weight:500;font-size:22px;">睡眠状态记录:</div>
         
         </div>
         <div style="width:100%;height:100%;padding-top:20px;">
             <pie></pie>
         </div>
       </div>
       <div class="centerbox5">
        <div  style="display:flex;align-items: center;">
            <div style="width:6px;height:22px;background: #2CADFF;margin-right:10px;"></div>
            <div style="font-weight:500;font-size:22px;">打呼噜和呼吸暂停统计:</div>
         </div>
         <div style="width:100%;height:100%;padding-top:20px;">
             <ltop></ltop>
         </div>
       
       </div>
   </section>
</template>
<script>
import ltop from './ltop.vue'
import pie from './pie.vue'
export default {
    data() {
    return {
      value1:''
    };
  },
    methods: {
      getToday(){
        const today = new Date();
        const year = today.getFullYear();
        const month = (today.getMonth() + 1).toString().padStart(2, '0');
        const day = today.getDate().toString().padStart(2, '0');
        return `${year}-${month}-${day}`;
      }
    },
    mounted(){
      this.value1 = this.getToday()
    },
    components:{
      ltop,
      pie
    }
}
</script>

<style lang='scss' scoped>
*{
  font-family: '等线' !important;
}
.maincontainer{
  width:100%;
  height:100%;
  overflow-y: scroll;
  overflow-x: hidden;
  background: #F5FAFD;
  padding:20px;
  .head{
    width:100%;
    height:100px;
    padding-top:10px;
    padding-left:2px;
    position: relative;
  }
  .centerbox{
    width:100%;
    height:200px;
    background: #fff;
    margin-top:20px;
    border-radius:10px;
    box-shadow: 10px 10px 20px rgba(0, 0, 0, 0.1);
    padding:20px;
    font-size:20px;
  }
  .centerbox1{
    width:100%;
    height:200px;
    background: #fff;
    margin-top:20px;
    border-radius:10px;
    box-shadow: 10px 10px 20px rgba(0, 0, 0, 0.1); 
    padding:20px;
    font-size:20px;
  }
  .centerbox2{
    width:100%;
    height:200px;
    background: #fff;
    margin-top:20px;
    border-radius:10px;
    box-shadow: 10px 10px 20px rgba(0, 0, 0, 0.1);
     padding:20px;
    font-size:20px;
  }
  .centerbox3{
    width:100%;
    height:600px;
    background: #fff;
    margin-top:20px;
    border-radius:10px;
    box-shadow: 10px 10px 20px rgba(0, 0, 0, 0.1); 
    padding:20px;
    font-size:20px;
  }
  .centerbox4{
    width:100%;
    height:550px;
    background: #fff;
    margin-top:20px;
    border-radius:10px;
    box-shadow: 10px 10px 20px rgba(0, 0, 0, 0.1); 
    padding:20px;
    font-size:20px;
  }
  .centerbox5{
    width:100%;
    height:450px;
    background: #fff;
    margin-top:20px;
    border-radius:10px;
    box-shadow: 10px 10px 20px rgba(0, 0, 0, 0.1); 
    padding:20px;
    font-size:20px;
  }
}

</style>
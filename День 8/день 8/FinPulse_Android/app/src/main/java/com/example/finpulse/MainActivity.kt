package com.example.finpulse

import android.content.Context
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import org.json.JSONArray
import org.json.JSONObject
import java.text.NumberFormat
import java.util.Locale
import java.util.UUID

private val Ink = Color(0xFF172B4D)
private val Teal = Color(0xFF087F73)
private val Pale = Color(0xFFF3F7F7)
private val categories = listOf("Продукты", "Транспорт", "Кафе", "Дом", "Зарплата", "Другое")

data class Tx(val id:String, val title:String, val amount:Long, val income:Boolean, val date:String)
data class Budget(val category:String, val limit:Long)

class FinanceStore(context: Context) {
    private val prefs = context.getSharedPreferences("finpulse", Context.MODE_PRIVATE)
    var transactions by mutableStateOf(loadTransactions())
        private set
    var budgets by mutableStateOf(listOf(Budget("Продукты", 2500000), Budget("Транспорт", 800000), Budget("Кафе", 600000)))
        private set

    private fun loadTransactions(): List<Tx> {
        val raw = prefs.getString("transactions", null) ?: return listOf(
            Tx("1","Зарплата",18000000,true,"Сегодня"),
            Tx("2","Продукты",-245000,false,"Сегодня"),
            Tx("3","Транспорт",-85000,false,"Вчера"),
            Tx("4","Кафе",-120000,false,"Вчера")
        ).also { save(it) }
        return try {
            val a=JSONArray(raw); (0 until a.length()).map { i ->
                val o=a.getJSONObject(i); Tx(o.getString("id"),o.getString("title"),o.getLong("amount"),o.getBoolean("income"),o.getString("date"))
            }
        } catch (_:Exception) { emptyList() }
    }
    private fun save(list:List<Tx>) {
        val a=JSONArray()
        list.forEach { t -> a.put(JSONObject().put("id",t.id).put("title",t.title).put("amount",t.amount).put("income",t.income).put("date",t.date)) }
        prefs.edit().putString("transactions",a.toString()).apply()
    }
    fun add(title:String, rubles:Long, income:Boolean) {
        if (rubles<=0) return
        transactions = listOf(Tx(UUID.randomUUID().toString(),title,if(income) rubles*100 else -rubles*100,income,"Сегодня")) + transactions
        save(transactions)
    }
    fun delete(tx:Tx) { transactions=transactions.filterNot { it.id==tx.id }; save(transactions) }
    fun spent(category:String):Long = transactions.filter { !it.income && it.title==category }.sumOf { -it.amount }
    fun totalBalance():Long = 12500000L + transactions.sumOf { it.amount } - 17400000L // seeded starting balance + demo operations
    fun totalExpenses():Long = transactions.filter { !it.income }.sumOf { -it.amount }
    fun totalIncome():Long = transactions.filter { it.income }.sumOf { it.amount }
}
private fun money(cents:Long):String {
    val n=NumberFormat.getNumberInstance(Locale("ru","RU")).format(kotlin.math.abs(cents)/100)
    return (if(cents<0) "−" else "") + n + " ₽"
}

class MainActivity:ComponentActivity() {
    override fun onCreate(savedInstanceState:Bundle?) { super.onCreate(savedInstanceState)
        val store=FinanceStore(this)
        setContent { FinPulseApp(store) }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun FinPulseApp(store:FinanceStore) {
    var tab by remember { mutableStateOf(0) }
    var showAdd by remember { mutableStateOf(false) }
    MaterialTheme(colorScheme=lightColorScheme(primary=Teal, secondary=Color(0xFF52B6A6), background=Pale, surface=Color.White)) {
        Scaffold(
            containerColor=Pale,
            topBar={ TopAppBar(title={ Text("FinPulse",fontWeight=FontWeight.Bold,color=Ink) }, actions={
                IconButton(onClick={showAdd=true}) { Icon(Icons.Default.Add,"Добавить",tint=Teal) }
            }, colors=TopAppBarDefaults.topAppBarColors(containerColor=Pale)) },
            bottomBar={
                NavigationBar(containerColor=Color.White) {
                    listOf("Главная","Операции","Бюджеты","Аналитика").forEachIndexed { i,s ->
                        NavigationBarItem(selected=tab==i,onClick={tab=i},icon={
                            Icon(listOf(Icons.Default.Home,Icons.Default.ReceiptLong,Icons.Default.PieChart,Icons.Default.BarChart)[i],s)
                        },label={Text(s)})
                    }
                }
            },
            floatingActionButton={ if(tab<2) FloatingActionButton(onClick={showAdd=true},containerColor=Teal,contentColor=Color.White){Icon(Icons.Default.Add,"Добавить")} }
        ) { padding ->
            Box(Modifier.padding(padding).fillMaxSize()) {
                when(tab) {
                    0 -> Dashboard(store) { showAdd=true }
                    1 -> Transactions(store)
                    2 -> BudgetsScreen(store)
                    else -> Analytics(store)
                }
            }
        }
        if(showAdd) AddTransactionDialog(onDismiss={showAdd=false},onSave={title,amount,income->store.add(title,amount,income);showAdd=false})
    }
}

@Composable
fun Dashboard(store:FinanceStore,onAdd:()->Unit) {
    LazyColumn(Modifier.fillMaxSize().padding(horizontal=18.dp),verticalArrangement=Arrangement.spacedBy(14.dp)) {
        item { Spacer(Modifier.height(2.dp)); Text("Ваши финансы",color=Color.Gray,fontSize=14.sp) }
        item {
            Card(colors=CardDefaults.cardColors(containerColor=Ink),shape=RoundedCornerShape(24.dp),modifier=Modifier.fillMaxWidth()) {
                Column(Modifier.padding(22.dp)) {
                    Text("ОБЩИЙ БАЛАНС",color=Color(0xFFB8D5D5),fontSize=12.sp,fontWeight=FontWeight.Bold)
                    Spacer(Modifier.height(8.dp))
                    Text(money(store.totalBalance()),color=Color.White,fontSize=32.sp,fontWeight=FontWeight.Bold)
                    Spacer(Modifier.height(20.dp))
                    Row(Modifier.fillMaxWidth(),horizontalArrangement=Arrangement.SpaceBetween) {
                        Column { Text("Доходы",color=Color.LightGray); Text("+${money(store.totalIncome())}",color=Color(0xFF73D6B0),fontWeight=FontWeight.SemiBold) }
                        Column { Text("Расходы",color=Color.LightGray); Text(money(store.totalExpenses()),color=Color(0xFFFFA69A),fontWeight=FontWeight.SemiBold) }
                    }
                }
            }
        }
        item { Row(Modifier.fillMaxWidth(),horizontalArrangement=Arrangement.SpaceBetween,verticalAlignment=Alignment.CenterVertically) {
            Text("Последние операции",fontSize=19.sp,fontWeight=FontWeight.Bold,color=Ink)
            Text("Все",color=Teal,modifier=Modifier.clickable { })
        } }
        items(store.transactions.take(5)) { TransactionRow(it) {} }
        item { OutlinedButton(onClick=onAdd,modifier=Modifier.fillMaxWidth(),shape=RoundedCornerShape(14.dp)){Icon(Icons.Default.Add,null);Text(" Добавить операцию")} }
    }
}

@Composable
fun Transactions(store:FinanceStore) {
    Column(Modifier.fillMaxSize().padding(horizontal=18.dp)) {
        Text("История операций",fontSize=22.sp,fontWeight=FontWeight.Bold,color=Ink,modifier=Modifier.padding(vertical=12.dp))
        if(store.transactions.isEmpty()) Text("Операций пока нет",color=Color.Gray)
        LazyColumn(verticalArrangement=Arrangement.spacedBy(8.dp)) {
            items(store.transactions,key={it.id}) { tx -> TransactionRow(tx){store.delete(tx)} }
        }
    }
}
@Composable
fun TransactionRow(tx:Tx,onDelete:()->Unit) {
    Card(colors=CardDefaults.cardColors(containerColor=Color.White),shape=RoundedCornerShape(16.dp),modifier=Modifier.fillMaxWidth()) {
        Row(Modifier.padding(14.dp),verticalAlignment=Alignment.CenterVertically) {
            Box(Modifier.size(42.dp).background(if(tx.income) Color(0xFFE2F5EE) else Color(0xFFFFEFEC),CircleShape),contentAlignment=Alignment.Center) {
                Icon(if(tx.income) Icons.Default.ArrowDownward else Icons.Default.ArrowUpward,null,tint=if(tx.income) Teal else Color(0xFFD66A58))
            }
            Column(Modifier.weight(1f).padding(start=12.dp)) { Text(tx.title,fontWeight=FontWeight.SemiBold,color=Ink); Text(tx.date,color=Color.Gray,fontSize=12.sp) }
            Text((if(tx.income) "+" else "−")+money(kotlin.math.abs(tx.amount)),fontWeight=FontWeight.Bold,color=if(tx.income) Teal else Ink)
            IconButton(onClick=onDelete) { Icon(Icons.Default.DeleteOutline,"Удалить",tint=Color.Gray) }
        }
    }
}
@Composable
fun BudgetsScreen(store:FinanceStore) {
    LazyColumn(Modifier.fillMaxSize().padding(horizontal=18.dp),verticalArrangement=Arrangement.spacedBy(14.dp)) {
        item { Text("Бюджеты на месяц",fontSize=22.sp,fontWeight=FontWeight.Bold,color=Ink,modifier=Modifier.padding(vertical=12.dp)) }
        items(store.budgets) { b ->
            val used=store.spent(b.category); val progress=(used.toFloat()/b.limit).coerceIn(0f,1f)
            Card(colors=CardDefaults.cardColors(containerColor=Color.White),shape=RoundedCornerShape(18.dp)) {
                Column(Modifier.padding(18.dp)) {
                    Row(Modifier.fillMaxWidth(),horizontalArrangement=Arrangement.SpaceBetween) { Text(b.category,fontWeight=FontWeight.Bold,color=Ink); Text("${(progress*100).toInt()}%",color=if(progress>=.8f) Color(0xFFD66A35) else Teal,fontWeight=FontWeight.Bold) }
                    Spacer(Modifier.height(10.dp))
                    LinearProgressIndicator(progress={progress},modifier=Modifier.fillMaxWidth().height(9.dp),color=if(progress>=.8f) Color(0xFFE49A42) else Teal,trackColor=Color(0xFFE7EEEE))
                    Spacer(Modifier.height(8.dp))
                    Text("${money(used)} из ${money(b.limit)}",color=Color.Gray,fontSize=13.sp)
                    if(progress>=1f) Text("Лимит превышен!",color=Color(0xFFB84A35),fontWeight=FontWeight.Bold)
                    else if(progress>=.8f) Text("Внимание: использовано 80% бюджета",color=Color(0xFFB87825),fontSize=12.sp)
                }
            }
        }
        item { Text("Лимиты демонстрационные. Валюта: RUB.",color=Color.Gray,fontSize=12.sp) }
    }
}
@Composable
fun Analytics(store:FinanceStore) {
    val expenses=store.transactions.filter{!it.income}.groupBy{it.title}.mapValues{e->e.value.sumOf{kotlin.math.abs(k.amount)}}
    val total=expenses.values.sum().coerceAtLeast(1L)
    LazyColumn(Modifier.fillMaxSize().padding(horizontal=18.dp),verticalArrangement=Arrangement.spacedBy(14.dp)) {
        item { Text("Аналитика расходов",fontSize=22.sp,fontWeight=FontWeight.Bold,color=Ink,modifier=Modifier.padding(vertical=12.dp)) }
        item {
            Card(colors=CardDefaults.cardColors(containerColor=Color.White),shape=RoundedCornerShape(18.dp)) {
                Column(Modifier.padding(18.dp)) {
                    Text("Расходы за весь период",color=Color.Gray)
                    Text(money(store.totalExpenses()),fontSize=28.sp,fontWeight=FontWeight.Bold,color=Ink)
                    Spacer(Modifier.height(14.dp))
                    expenses.entries.sortedByDescending{it.value}.forEach { (name,value) ->
                        Row(Modifier.fillMaxWidth(),horizontalArrangement=Arrangement.SpaceBetween) { Text(name,color=Ink); Text("${(value*100/total).toInt()}%",color=Teal,fontWeight=FontWeight.Bold) }
                        LinearProgressIndicator(progress={(value.toFloat()/total).coerceIn(0f,1f)},modifier=Modifier.fillMaxWidth().padding(top=5.dp,bottom=12.dp).height(7.dp),color=Teal,trackColor=Color(0xFFE7EEEE))
                    }
                }
            }
        }
        item { Text("Доли рассчитаны по локальным операциям.",color=Color.Gray,fontSize=12.sp) }
    }
}

@Composable
fun AddTransactionDialog(onDismiss:()->Unit,onSave:(String,Long,Boolean)->Unit) {
    var title by remember { mutableStateOf("Продукты") }
    var amount by remember { mutableStateOf("") }
    var income by remember { mutableStateOf(false) }
    AlertDialog(onDismissRequest=onDismiss,title={Text("Новая операция",fontWeight=FontWeight.Bold)},text={
        Column(verticalArrangement=Arrangement.spacedBy(12.dp)) {
            Row(horizontalArrangement=Arrangement.spacedBy(8.dp)) {
                FilterChip(selected=!income,onClick={income=false},label={Text("Расход")})
                FilterChip(selected=income,onClick={income=true},label={Text("Доход")})
            }
            Text("Категория")
            var expanded by remember { mutableStateOf(false) }
            Box {
                OutlinedButton(onClick={expanded=true},modifier=Modifier.fillMaxWidth()) { Text(title); Spacer(Modifier.weight(1f)); Icon(Icons.Default.ArrowDropDown,null) }
                DropdownMenu(expanded=expanded,onDismissRequest={expanded=false}) {
                    categories.filter { if(income) it=="Зарплата" || it=="Другое" else it!="Зарплата" }.forEach { c ->
                        DropdownMenuItem(text={Text(c)},onClick={title=c;expanded=false})
                    }
                }
            }
            OutlinedTextField(value=amount,onValueChange={amount=it.filter{ch->ch.isDigit()}},label={Text("Сумма, ₽")},keyboardOptions=KeyboardOptions(keyboardType=KeyboardType.Number),singleLine=true,modifier=Modifier.fillMaxWidth())
        }
    },confirmButton={TextButton(onClick={amount.toLongOrNull()?.let{if(it>0) onSave(title,it,income)}}){Text("Сохранить")}},dismissButton={TextButton(onClick=onDismiss){Text("Отмена")}})
}

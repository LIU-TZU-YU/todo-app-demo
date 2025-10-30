# app.py

from flask import Flask, render_template, request, redirect, url_for

# 創建 Flask 應用程式實例
app = Flask(__name__)

# 模擬一個簡單的資料庫 (用 Python 列表來儲存待辦事項)
# 每個待辦事項是一個字典，包含 'id' 和 'task'
todos = [
    {'id': 1, 'task': '學習 Python Flask'},
    {'id': 2, 'task': '將專案推送到 GitHub'}
]
next_id = 3 # 用來給新的待辦事項分配 ID

# --- 路由 (Routes) ---

# 根目錄 (顯示待辦事項清單)
@app.route('/')
def index():
    # 渲染 'index.html' 模板，並傳遞 todos 列表給它
    return render_template('index.html', todos=todos)

# 新增待辦事項
@app.route('/add', methods=['POST'])
def add_todo():
    global next_id
    
    # 從表單中取得使用者輸入的 task 內容
    task_content = request.form.get('task')
    
    if task_content:
        # 建立新的待辦事項並加入列表
        new_todo = {'id': next_id, 'task': task_content}
        todos.append(new_todo)
        next_id += 1 # ID 遞增
        
    # 重定向回首頁 '/'
    return redirect(url_for('index'))

# 啟動應用程式 (只有在本機執行時才作用)
if __name__ == '__main__':
    # debug=True 可以在程式碼變更時自動重載伺服器
    app.run(debug=True)
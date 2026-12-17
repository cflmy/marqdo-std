
# @exec process

## 运行

`params(程序, 参数列表, 选项 = None)`

在项目模式下运行一个显式授权的可执行文件，等待真实终态。程序文本必须与
--allow-process PROGRAM 精确匹配；不经过 shell。选项是可选 Map：

- timeout_ms：1 到 600000，默认 5000；
- output_limit：1024 到 16777216，默认 1048576，stdout/stderr 共用；
- cwd：项目内已存在目录，默认项目根；
- stdin：可选 UTF-8 文本，最多 1 MiB，默认关闭；
- env_names：需要逐个 --allow-env 授权的环境变量名。

环境只保留 PATH 和显式授权的名称。先检查结果的 ok。成功时从 value 读取
termination、exit_code、signal、timed_out、duration_ms、stdout、stderr、
stdout_truncated 和 stderr_truncated。非零退出和超时都是进程终态。
例如超时会返回 timed_out=true 和 exit_code=None，不能据此自动重试。

可恢复的启动失败有 code 与 message，例如 process.not_found 表示程序不存在，
应先核对调用方指定的程序路径。非 UTF-8 输出返回 process.output_not_unicode。
缺少授权会使本次执行以 permission.denied 失败。请先检查权限范围和程序身份。

`return resource.request("process.run", [程序, 参数列表, 选项])`

## 启动

`params(程序, 参数列表, 选项 = None)`

用同一套有界监督启动长任务，立即返回运行期资源句柄；程序授权与选项同“运行”。
单次运行最多同时保留 8 个任务句柄，运行结束时监督器会终止并回收所有存活任务。

`return resource.request("process.spawn", [程序, 参数列表, 选项])`

## 状态

`params(任务)`

读取任务状态：state 为 running、exited、signaled、timed_out 或 canceled，
并附带退出码、信号、耗时、已捕获字节数和截断标记；不阻塞。

`return resource.request("process.status", [任务])`

## 输出

`params(任务)`

读取任务到目前为止的有界累计输出，附带 eof 与截断标记。运行中的快照可能结束在
多字节码点中间，因此用有损文本并显式返回 stdout_lossy/stderr_lossy；终态结果仍
使用严格 UTF-8。

`return resource.request("process.output", [任务])`

## 等待

`params(任务, 选项 = None)`

在等待预算内等待真实终态。选项只接受 timeout_ms，默认 5000；预算到期时任务仍在
运行并返回 process.wait_timeout，可继续 status/output、再次等待或取消。

`return resource.request("process.wait", [任务, 选项])`

## 取消

`params(任务)`

终止任务所在进程组并回收；已终态时返回 canceled=false。

`return resource.request("process.cancel", [任务])`

## 关闭

`params(任务)`

取消存活任务并释放任务句柄；重复关闭返回 resource.closed。

`return resource.request("process.close", [任务])`

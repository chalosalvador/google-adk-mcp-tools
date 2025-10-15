# Deploy the agent
```bash
adk deploy agent_engine \  
  --project PROJECT_NAME \ 
  --region us-central1 \                                      
  --staging_bucket gs://STORAGE_BUCKET_NAME \
  --display_name test-agent \
test_agent
```

# Make multiple requests to the agent

Execute the following command to make three or more requests to the agent in different terminal windows.

```bash
curl -X POST 'https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_NAME/locations/us-central1/reasoningEngines/AGENT_ENGINE_ID:streamQuery?alt=sse' \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H 'Content-Type: application/json' \
-d '{"class_method":"stream_query","input":{"user_id":"user_3efc04a1","message":"Create a custom map of Boston landmarks with pop-up descriptions"}}'
```

It usually works the first time or after a long period of time. But if the requests are made again and again, it will start to fail. Only the first request will work and other requests will hang or fail directly.

Sometimes it will just fail without any error message, other times it will hang for a while and then fail with an error message.

```
curl: (16) Error in the HTTP2 framing layer
```


The logs in Google cloud console show the following relevant errors:
```
[
  {
    "textPayload": "[9]       INFO:     169.254.169.126:63010 - \"POST /api/stream_reasoning_engine HTTP/1.1\" 200 OK",
    "insertId": "68ef83ca0006856e01767f24",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:21:46.427374Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stdout",
    "receiveTimestamp": "2025-10-15T11:21:46.434800797Z"
  },
  {
    "textPayload": "[8]       INFO:     169.254.169.126:63020 - \"POST /api/stream_reasoning_engine HTTP/1.1\" 200 OK",
    "insertId": "68ef83cb00043224aaf522e9",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:21:47.274980Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stdout",
    "receiveTimestamp": "2025-10-15T11:21:47.434253472Z"
  },
  {
    "textPayload": "[9]       WARNING:  Error during disconnected session cleanup: generator didn't stop after athrow()",
    "insertId": "68ef83cb0005841e3e7a4fe4",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:21:47.361502Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:47.373727578Z"
  },
  {
    "textPayload": "[8]       WARNING:  Error during disconnected session cleanup: generator didn't stop after athrow()",
    "insertId": "68ef83cc00084b06b6c3e812",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:48.543494Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:48.701870991Z"
  },
  {
    "textPayload": "[8]       INFO:     169.254.169.126:63034 - \"POST /api/stream_reasoning_engine HTTP/1.1\" 200 OK",
    "insertId": "68ef83cc000ee4c67ac1cb61",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:21:48.976070Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stdout",
    "receiveTimestamp": "2025-10-15T11:21:49.100484940Z"
  },
  {
    "textPayload": "[9]       ERROR:    an error occurred during closing of asynchronous generator <async_generator object streamablehttp_client at 0x7f28cc1ac040>",
    "insertId": "68ef83df0006d6d66b4de65d",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448214Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "asyncgen: <async_generator object streamablehttp_client at 0x7f28cc1ac040>",
    "insertId": "68ef83df0006d6e4aa2009fc",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448228Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "  + Exception Group Traceback (most recent call last):",
    "insertId": "68ef83df0006d6f8be58e20f",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448248Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "  |   File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/anyio/_backends/_asyncio.py\", line 772, in __aexit__",
    "insertId": "68ef83df0006d6ffcf003417",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448255Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "  |     raise BaseExceptionGroup(",
    "insertId": "68ef83df0006d705ab0bcf3f",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448261Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "  | exceptiongroup.BaseExceptionGroup: unhandled errors in a TaskGroup (1 sub-exception)",
    "insertId": "68ef83df0006d70eb05bb800",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448270Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "  +-+---------------- 1 ----------------",
    "insertId": "68ef83df0006d71244fcf0e8",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448274Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "    | Traceback (most recent call last):",
    "insertId": "68ef83df0006d71aa4fb8fa3",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448282Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "    |   File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/mcp/client/streamable_http.py\", line 502, in streamablehttp_client",
    "insertId": "68ef83df0006d71eb7c4c39b",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448286Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "    |     yield (",
    "insertId": "68ef83df0006d72398c466a3",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448291Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "    | GeneratorExit",
    "insertId": "68ef83df0006d727f0831572",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448295Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "    +------------------------------------",
    "insertId": "68ef83df0006d72b073015e9",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448299Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "During handling of the above exception, another exception occurred:",
    "insertId": "68ef83df0006d731207367b2",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448305Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "Traceback (most recent call last):\n  File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/mcp/client/streamable_http.py\", line 478, in streamablehttp_client\n    async with anyio.create_task_group() as tg:\n  File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/anyio/_backends/_asyncio.py\", line 778, in __aexit__\n    if self.cancel_scope.__exit__(type(exc), exc, exc.__traceback__):\n  File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/anyio/_backends/_asyncio.py\", line 457, in __exit__\n    raise RuntimeError(\nRuntimeError: Attempted to exit cancel scope in a different task than it was entered in",
    "insertId": "68ef83df0006d74a313623f4",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448330Z",
    "severity": "ERROR",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "[8]       ERROR:    an error occurred during closing of asynchronous generator <async_generator object streamablehttp_client at 0x7f8d34d3cc40>",
    "insertId": "68ef83e00003aa80b5646a3d",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240256Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "asyncgen: <async_generator object streamablehttp_client at 0x7f8d34d3cc40>",
    "insertId": "68ef83e00003aa8c2fbee23d",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240268Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "  + Exception Group Traceback (most recent call last):",
    "insertId": "68ef83e00003aaa145e4eff6",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240289Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "  |   File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/anyio/_backends/_asyncio.py\", line 772, in __aexit__",
    "insertId": "68ef83e00003aaa722e60898",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240295Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "  |     raise BaseExceptionGroup(",
    "insertId": "68ef83e00003aaacde942664",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240300Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "  | exceptiongroup.BaseExceptionGroup: unhandled errors in a TaskGroup (1 sub-exception)",
    "insertId": "68ef83e00003aab4e01546ac",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240308Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "  +-+---------------- 1 ----------------",
    "insertId": "68ef83e00003aab84d90a982",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240312Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "    | Traceback (most recent call last):",
    "insertId": "68ef83e00003aabf95f0ed45",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240319Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "    |   File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/mcp/client/streamable_http.py\", line 502, in streamablehttp_client",
    "insertId": "68ef83e00003aac3c2547337",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240323Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "    |     yield (",
    "insertId": "68ef83e00003aac7e08064d9",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240327Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "    | GeneratorExit",
    "insertId": "68ef83e00003aacb977139de",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240331Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "    +------------------------------------",
    "insertId": "68ef83e00003aace074027b0",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240334Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "During handling of the above exception, another exception occurred:",
    "insertId": "68ef83e00003aad31da42af9",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240339Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "Traceback (most recent call last):\n  File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/mcp/client/streamable_http.py\", line 478, in streamablehttp_client\n    async with anyio.create_task_group() as tg:\n  File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/anyio/_backends/_asyncio.py\", line 778, in __aexit__\n    if self.cancel_scope.__exit__(type(exc), exc, exc.__traceback__):\n  File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/anyio/_backends/_asyncio.py\", line 457, in __exit__\n    raise RuntimeError(\nRuntimeError: Attempted to exit cancel scope in a different task than it was entered in",
    "insertId": "68ef83e00003aaedb386dcbc",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240365Z",
    "severity": "ERROR",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  }
]
```

### FULL LOG
```
[
  {
    "textPayload": "[9]       INFO:     169.254.169.126:63010 - \"POST /api/stream_reasoning_engine HTTP/1.1\" 200 OK",
    "insertId": "68ef83ca0006856e01767f24",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:21:46.427374Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stdout",
    "receiveTimestamp": "2025-10-15T11:21:46.434800797Z"
  },
  {
    "textPayload": "[8]       INFO:     169.254.169.126:63020 - \"POST /api/stream_reasoning_engine HTTP/1.1\" 200 OK",
    "insertId": "68ef83cb00043224aaf522e9",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:21:47.274980Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stdout",
    "receiveTimestamp": "2025-10-15T11:21:47.434253472Z"
  },
  {
    "textPayload": "[9]       WARNING:  Error during disconnected session cleanup: generator didn't stop after athrow()",
    "insertId": "68ef83cb0005841e3e7a4fe4",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:21:47.361502Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:47.373727578Z"
  },
  {
    "textPayload": "[9]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83cb0006ce6c211d9dac",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:47.446060Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:47.702459045Z"
  },
  {
    "textPayload": "[9]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83cb0006cedf331412c1",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:21:47.446175Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:47.702459045Z"
  },
  {
    "textPayload": "[8]       WARNING:  Error during disconnected session cleanup: generator didn't stop after athrow()",
    "insertId": "68ef83cc00084b06b6c3e812",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:48.543494Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:48.701870991Z"
  },
  {
    "textPayload": "[8]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83cc0009e40945316ddb",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:21:48.648201Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:48.701870991Z"
  },
  {
    "textPayload": "[8]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83cc0009e4c48b17cb8e",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:48.648388Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:48.701870991Z"
  },
  {
    "textPayload": "[9]       WARNING:  Warning: there are non-text parts in the response: ['thought_signature', 'function_call'], returning concatenated text result from text parts. Check the full candidates.content.parts accessor to get the full model response.",
    "insertId": "68ef83cc000dc5a42ef2b453",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:48.902564Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:49.036248689Z"
  },
  {
    "textPayload": "[9]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83cc000e60bb318f04eb",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:48.942267Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:49.036248689Z"
  },
  {
    "textPayload": "[9]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83cc000e61f10373bd0c",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:48.942577Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:49.036248689Z"
  },
  {
    "textPayload": "[8]       INFO:     169.254.169.126:63034 - \"POST /api/stream_reasoning_engine HTTP/1.1\" 200 OK",
    "insertId": "68ef83cc000ee4c67ac1cb61",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:21:48.976070Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stdout",
    "receiveTimestamp": "2025-10-15T11:21:49.100484940Z"
  },
  {
    "textPayload": "[9]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83cd000443bf44e935cb",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:21:49.279487Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:49.369315711Z"
  },
  {
    "textPayload": "[9]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83cd00044421f93a7e75",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:21:49.279585Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:49.369315711Z"
  },
  {
    "textPayload": "[8]       WARNING:  Warning: there are non-text parts in the response: ['thought_signature', 'function_call'], returning concatenated text result from text parts. Check the full candidates.content.parts accessor to get the full model response.",
    "insertId": "68ef83cd000c53ded471db75",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:49.807902Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:50.033423830Z"
  },
  {
    "textPayload": "[8]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83cd000cadef2096410f",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:21:49.830959Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:50.033423830Z"
  },
  {
    "textPayload": "[8]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83cd000caeb8a4f6f166",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:21:49.831160Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:50.033423830Z"
  },
  {
    "textPayload": "[8]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83ce000281a556abb579",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:21:50.164261Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:50.367713087Z"
  },
  {
    "textPayload": "[8]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83ce000282359ccf4217",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:50.164405Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:50.367713087Z"
  },
  {
    "textPayload": "[9]       WARNING:  Warning: there are non-text parts in the response: ['thought_signature', 'function_call'], returning concatenated text result from text parts. Check the full candidates.content.parts accessor to get the full model response.",
    "insertId": "68ef83cf000c6efc7e51afcc",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:21:51.814844Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:52.032301665Z"
  },
  {
    "textPayload": "[9]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83cf000d05dab05cab45",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:21:51.853466Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:52.032301665Z"
  },
  {
    "textPayload": "[9]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83cf000d06405ed8027c",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:51.853568Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:52.032301665Z"
  },
  {
    "textPayload": "[8]       WARNING:  Warning: there are non-text parts in the response: ['thought_signature', 'function_call'], returning concatenated text result from text parts. Check the full candidates.content.parts accessor to get the full model response.",
    "insertId": "68ef83d00006e8fc77db66e8",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:21:52.452860Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:52.699162333Z"
  },
  {
    "textPayload": "[8]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83d00007901e0fceaa9d",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:52.495646Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:52.699162333Z"
  },
  {
    "textPayload": "[8]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83d0000790818a743a5d",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:52.495745Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:52.699162333Z"
  },
  {
    "textPayload": "[9]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83d0000c74eab7cc00a3",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:52.816362Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:53.031629231Z"
  },
  {
    "textPayload": "[9]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83d0000c76069143b396",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:21:52.816646Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:53.031629231Z"
  },
  {
    "textPayload": "[8]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83d10004eb48c75e1a03",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:21:53.322376Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:53.365687504Z"
  },
  {
    "textPayload": "[8]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83d10004ebb06a217a56",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:21:53.322480Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:21:53.365687504Z"
  },
  {
    "textPayload": "[9]       WARNING:  Warning: there are non-text parts in the response: ['thought_signature'], returning concatenated text result from text parts. Check the full candidates.content.parts accessor to get the full model response.",
    "insertId": "68ef83df0003c7f04eae881e",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:07.247792Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.255693353Z"
  },
  {
    "textPayload": "[9]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83df00044f76226d281c",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:07.282486Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "[9]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83df00044fd205d26de6",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:07.282578Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "[9]       ERROR:    an error occurred during closing of asynchronous generator <async_generator object streamablehttp_client at 0x7f28cc1ac040>",
    "insertId": "68ef83df0006d6d66b4de65d",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448214Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "asyncgen: <async_generator object streamablehttp_client at 0x7f28cc1ac040>",
    "insertId": "68ef83df0006d6e4aa2009fc",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448228Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "  + Exception Group Traceback (most recent call last):",
    "insertId": "68ef83df0006d6f8be58e20f",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448248Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "  |   File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/anyio/_backends/_asyncio.py\", line 772, in __aexit__",
    "insertId": "68ef83df0006d6ffcf003417",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448255Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "  |     raise BaseExceptionGroup(",
    "insertId": "68ef83df0006d705ab0bcf3f",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448261Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "  | exceptiongroup.BaseExceptionGroup: unhandled errors in a TaskGroup (1 sub-exception)",
    "insertId": "68ef83df0006d70eb05bb800",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448270Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "  +-+---------------- 1 ----------------",
    "insertId": "68ef83df0006d71244fcf0e8",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448274Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "    | Traceback (most recent call last):",
    "insertId": "68ef83df0006d71aa4fb8fa3",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448282Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "    |   File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/mcp/client/streamable_http.py\", line 502, in streamablehttp_client",
    "insertId": "68ef83df0006d71eb7c4c39b",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448286Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "    |     yield (",
    "insertId": "68ef83df0006d72398c466a3",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448291Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "    | GeneratorExit",
    "insertId": "68ef83df0006d727f0831572",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448295Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "    +------------------------------------",
    "insertId": "68ef83df0006d72b073015e9",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448299Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "During handling of the above exception, another exception occurred:",
    "insertId": "68ef83df0006d731207367b2",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448305Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "Traceback (most recent call last):\n  File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/mcp/client/streamable_http.py\", line 478, in streamablehttp_client\n    async with anyio.create_task_group() as tg:\n  File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/anyio/_backends/_asyncio.py\", line 778, in __aexit__\n    if self.cancel_scope.__exit__(type(exc), exc, exc.__traceback__):\n  File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/anyio/_backends/_asyncio.py\", line 457, in __exit__\n    raise RuntimeError(\nRuntimeError: Attempted to exit cancel scope in a different task than it was entered in",
    "insertId": "68ef83df0006d74a313623f4",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:07.448330Z",
    "severity": "ERROR",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:07.589959962Z"
  },
  {
    "textPayload": "[8]       WARNING:  Warning: there are non-text parts in the response: ['thought_signature'], returning concatenated text result from text parts. Check the full candidates.content.parts accessor to get the full model response.",
    "insertId": "68ef83e00000b608be1aa6c2",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:08.046600Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "[8]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83e000011813fce6a64b",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:08.071699Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "[8]       WARNING:  auth_config or auth_config.auth_scheme is missing. Will skip authentication.Using FunctionTool instead if authentication is not required.",
    "insertId": "68ef83e00001189670e541e9",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:08.071830Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "[8]       ERROR:    an error occurred during closing of asynchronous generator <async_generator object streamablehttp_client at 0x7f8d34d3cc40>",
    "insertId": "68ef83e00003aa80b5646a3d",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240256Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "asyncgen: <async_generator object streamablehttp_client at 0x7f8d34d3cc40>",
    "insertId": "68ef83e00003aa8c2fbee23d",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240268Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "  + Exception Group Traceback (most recent call last):",
    "insertId": "68ef83e00003aaa145e4eff6",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240289Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "  |   File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/anyio/_backends/_asyncio.py\", line 772, in __aexit__",
    "insertId": "68ef83e00003aaa722e60898",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240295Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "  |     raise BaseExceptionGroup(",
    "insertId": "68ef83e00003aaacde942664",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240300Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "  | exceptiongroup.BaseExceptionGroup: unhandled errors in a TaskGroup (1 sub-exception)",
    "insertId": "68ef83e00003aab4e01546ac",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240308Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "  +-+---------------- 1 ----------------",
    "insertId": "68ef83e00003aab84d90a982",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240312Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "    | Traceback (most recent call last):",
    "insertId": "68ef83e00003aabf95f0ed45",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240319Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "    |   File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/mcp/client/streamable_http.py\", line 502, in streamablehttp_client",
    "insertId": "68ef83e00003aac3c2547337",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240323Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "    |     yield (",
    "insertId": "68ef83e00003aac7e08064d9",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240327Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "    | GeneratorExit",
    "insertId": "68ef83e00003aacb977139de",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736",
        "location": "us-central1"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240331Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "    +------------------------------------",
    "insertId": "68ef83e00003aace074027b0",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "reasoning_engine_id": "2536709664721076224",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240334Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "During handling of the above exception, another exception occurred:",
    "insertId": "68ef83e00003aad31da42af9",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "reasoning_engine_id": "2536709664721076224",
        "location": "us-central1",
        "resource_container": "575926294736"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240339Z",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  },
  {
    "textPayload": "Traceback (most recent call last):\n  File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/mcp/client/streamable_http.py\", line 478, in streamablehttp_client\n    async with anyio.create_task_group() as tg:\n  File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/anyio/_backends/_asyncio.py\", line 778, in __aexit__\n    if self.cancel_scope.__exit__(type(exc), exc, exc.__traceback__):\n  File \"/home/appuser/.cache/pypoetry/virtualenvs/reasoning-engine-assembly-service-MATOk_fk-py3.10/lib/python3.10/site-packages/anyio/_backends/_asyncio.py\", line 457, in __exit__\n    raise RuntimeError(\nRuntimeError: Attempted to exit cancel scope in a different task than it was entered in",
    "insertId": "68ef83e00003aaedb386dcbc",
    "resource": {
      "type": "aiplatform.googleapis.com/ReasoningEngine",
      "labels": {
        "location": "us-central1",
        "resource_container": "575926294736",
        "reasoning_engine_id": "2536709664721076224"
      }
    },
    "timestamp": "2025-10-15T11:22:08.240365Z",
    "severity": "ERROR",
    "logName": "projects/fb-tools-dev/logs/aiplatform.googleapis.com%2Freasoning_engine_stderr",
    "receiveTimestamp": "2025-10-15T11:22:08.259463193Z"
  }
]
```

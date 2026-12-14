# Zillow API

[English](#english) · [中文](#中文)

## English

This repo reads public Zillow data with Python or curl. You can search homes by city or ZIP code, read a home's details and Zestimate, and list real estate agents in a state. You need one EveryInfra API key. You do not need a Zillow account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 4 capabilities cost $1.39 per 1,000 calls (about $0.0014 per call). Failed calls and empty results are not charged. The EveryInfra Zillow API has 5 capabilities, all listed on the platform page: <https://everyinfra.com/en/zillow-api?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/zillow-api.git
cd zillow-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search "Austin, TX" --out homes.csv
python main.py home "<home url>" --out home.json
python main.py zip 78701 --out zip.csv
python main.py agents TX --out agents.csv
```

- For `search`, pass a city, area or ZIP text (for example Austin, TX). For `zip`, pass a five-digit US ZIP code. For `agents`, pass a two-letter state code (for example TX).
- For `home`, pass a homedetails link or a full address. The `url` from a `search` result works.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"zillow","action":"search","params":{"keyword":"Austin, TX"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `property_detail`, `zip_search`, and `agents` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `property_detail` | $1.39 |
| `zip_search` | $1.39 |
| `agents` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=en_pricing>
- Prices for the 1 other Zillow capability are on the platform page: <https://everyinfra.com/en/zillow-api?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=en_pricing>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `zpid` | Zillow's internal property ID, the primary key on that site. |
| `url` | Link to the record on the platform. |
| `address` | Full address, passed through as is. |
| `beds` | Number of bedrooms. |
| `baths` | Number of bathrooms. |
| `area_sqft` | Interior area in square feet (1 square meter is about 10.76 square feet). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/zillow-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=en_fields_search>

#### `property_detail` (property details)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `rent_zestimate` | Monthly rent estimated by Zillow. |
| `home_type` | Home type, using the original platform's categories (SINGLE_FAMILY / CONDO / TOWNHOUSE, and so on). |
| `bedrooms` | Number of bedrooms. |
| `bathrooms` | Number of bathrooms. |
| `area_sqft` | Interior area in square feet (1 square meter is about 10.76 square feet). |
| `year_built` | Year built. |
| `days_on_market` | Days on the market; the count may start before the home was listed on Zillow. |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/zillow-api/property_detail?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=en_fields_property_detail>

#### `zip_search` (ZIP code search)

| Field | Meaning |
|---|---|
| `zpid` | Zillow's internal property ID, the primary key on that site. |
| `beds` | Number of bedrooms. |
| `baths` | Number of bathrooms. |
| `area_sqft` | Interior area in square feet (1 square meter is about 10.76 square feet). |
| `is_zillow_owned` | Whether the home is owned by Zillow (a home bought through Zillow Offers). |
| `has_3d_model` | Whether a 3D home tour model is available. |
| `has_video` | Whether there is a video. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `zestimate` | Home value estimated by Zillow's valuation model. **Not a sale price or a listing price**. |

All parameters and fields: <https://everyinfra.com/en/zillow-api/zip_search?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=en_fields_zip_search>

#### `agents` (agents)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `business_name` | Name of the brokerage or agency (used in agent search results). |
| `types` | List of listing types. |
| `address` | Full address, passed through as is. |
| `city` | City name in the platform's language, not normalized. |
| `state` | State. |
| `postal_code` | Postal code. |
| `phone` | Contact phone number, passed through without format normalization. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `is_top_agent` | Whether Zillow marks the agent as a top agent. |
| `avatar_url` | Avatar image link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/zillow-api/agents?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=en_fields_agents>

### FAQ

**Do I need a Zillow account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=en_faq>

**Can I connect the Zillow API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=en_faq>.

**What legal points apply when I use Zillow data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Zillow data can I get?**

The EveryInfra Zillow API has 5 capabilities:

- keyword search
- ZIP code search
- profile or object details
- property details
- agents

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/zillow-api?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=en_faq>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search "Austin, TX" --out homes.csv` | 2026-11-29 19:12 | 20 | $0.001389 |
| `python main.py home "<home url>" --out home.json` | 2026-11-29 19:12 | 1 | $0.001389 |
| `python main.py zip 78701 --out zip.csv` | 2026-11-29 19:13 | 20 | $0.001389 |
| `python main.py agents TX --out agents.csv` | 2026-11-29 19:13 | 20 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Zillow 公开数据：按城市或邮编搜房源，读房源详情和估价，查某个州的房产经纪人。只需一把 EveryInfra API Key，不用 Zillow 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 4 个能力每千次 $1.39（每次约 $0.0014），失败和空结果不收费。Zillow 共 5 个能力：<https://everyinfra.com/zillow-api?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/zillow-api.git
cd zillow-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search "Austin, TX" --out homes.csv
python main.py home "<房源链接>" --out home.json
python main.py zip 78701 --out zip.csv
python main.py agents TX --out agents.csv
```

- `search` 传城市、地区或邮编文本（如 Austin, TX）；`zip` 传五位美国邮编；`agents` 传州的两位缩写（如 TX）。
- `home` 传 homedetails 房源链接或完整地址，可用 `search` 结果里的 `url`。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"zillow","action":"search","params":{"keyword":"Austin, TX"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`property_detail`、`zip_search`、`agents` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 房源详情 | `property_detail` | $1.39 |
| 邮编房源搜索 | `zip_search` | $1.39 |
| 房产经纪人 | `agents` | $1.39 |

- 按调用次数计费，每次约 $0.0014；失败、空结果、参数错误和鉴权失败都不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=zh_pricing>
- Zillow 其他 1 个能力的单价见平台页 <https://everyinfra.com/zillow-api?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=zh_pricing>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `zpid` | Zillow 内部房源 ID，该站的主键。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `address` | 详细地址，原文透传。 |
| `beds` | 卧室数量，与 bedrooms 同义。 |
| `baths` | 卫生间数量，与 bathrooms 同义。 |
| `area_sqft` | 室内面积，单位平方英尺（1 平方米 ≈ 10.76 平方英尺）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/zillow-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=zh_fields_search>

#### `property_detail`（房源详情）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `rent_zestimate` | Zillow 估算的月租金，同样是模型值不是实际租金。 |
| `home_type` | 房屋类型，原平台分类（SINGLE_FAMILY / CONDO / TOWNHOUSE 等）。 |
| `bedrooms` | 卧室数量。 |
| `bathrooms` | 卫生间数量，可能是小数（1.5 = 一个全卫加一个半卫，美国计法）。 |
| `area_sqft` | 室内面积，单位平方英尺（1 平方米 ≈ 10.76 平方英尺）。 |
| `year_built` | 建成年份。 |
| `days_on_market` | 在市场上的天数，可能早于上架 Zillow 的时间。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/zillow-api/property_detail?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=zh_fields_property_detail>

#### `zip_search`（邮编房源搜索）

| 字段 | 含义 |
|---|---|
| `zpid` | Zillow 内部房源 ID，该站的主键。 |
| `beds` | 卧室数量，与 bedrooms 同义。 |
| `baths` | 卫生间数量，与 bathrooms 同义。 |
| `area_sqft` | 室内面积，单位平方英尺（1 平方米 ≈ 10.76 平方英尺）。 |
| `is_zillow_owned` | 是否为 Zillow 自持房源（Zillow Offers 收购的房子）。 |
| `has_3d_model` | 是否有 3D 看房模型。 |
| `has_video` | 是否有视频。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `zestimate` | Zillow 估价模型给出的房屋估值。 |

完整参数和字段：<https://everyinfra.com/zillow-api/zip_search?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=zh_fields_zip_search>

#### `agents`（房产经纪人）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `name` | 名称。 |
| `business_name` | 经纪公司或机构名称（经纪人搜索结果里用）。 |
| `types` | 房源类型列表。 |
| `address` | 详细地址，原文透传。 |
| `city` | 城市名，用原平台的语言书写，未做中英归一。 |
| `state` | 州。 |
| `postal_code` | 邮编，与 zipcode 同义。 |
| `phone` | 联系电话，原文透传，未做号码格式归一。 |
| `rating` | 评分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `is_top_agent` | 该经纪人是否被 Zillow 标为优质经纪。 |
| `avatar_url` | 头像图片链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/zillow-api/agents?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=zh_fields_agents>

### 常见问题

**调用时要不要提供 Zillow 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=zh_faq>

**能把 Zillow 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=zh_faq>。

**用 Zillow 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 Zillow 的哪些数据？**

Zillow 有 5 个能力：关键词搜索、邮编房源搜索、主页或对象详情、房源详情、房产经纪人。每个能力的参数和返回字段见平台页 <https://everyinfra.com/zillow-api?utm_source=github&utm_medium=example_repo&utm_campaign=zillow-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search "Austin, TX" --out homes.csv` | 2026-11-29 19:12 | 20 | $0.001389 |
| `python main.py home "<房源链接>" --out home.json` | 2026-11-29 19:12 | 1 | $0.001389 |
| `python main.py zip 78701 --out zip.csv` | 2026-11-29 19:13 | 20 | $0.001389 |
| `python main.py agents TX --out agents.csv` | 2026-11-29 19:13 | 20 | $0.001389 |

`property_detail` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": 457905726,
  "text": "Explore the boundless interior design potential and craft ex…"
}
```

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT

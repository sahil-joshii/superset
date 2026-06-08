# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.

from datetime import datetime

import pytz

from superset.utils.dates import datetime_to_epoch


def test_epoch_returns_zero() -> None:
    assert datetime_to_epoch(datetime(1970, 1, 1)) == 0.0


def test_known_naive_datetime() -> None:
    # 2020-01-01 00:00:00 UTC = 1577836800000 ms
    assert datetime_to_epoch(datetime(2020, 1, 1)) == 1577836800000.0


def test_timezone_aware_utc_matches_naive() -> None:
    naive = datetime(2020, 1, 1)
    aware = pytz.utc.localize(datetime(2020, 1, 1))
    assert datetime_to_epoch(aware) == datetime_to_epoch(naive)


def test_timezone_aware_non_utc() -> None:
    eastern = pytz.timezone("US/Eastern")
    # 2020-01-01 00:00:00 US/Eastern = 2020-01-01 05:00:00 UTC
    aware_eastern = eastern.localize(datetime(2020, 1, 1))
    expected_ms = 1577836800000.0 + 5 * 3600 * 1000  # naive UTC midnight + 5h
    assert datetime_to_epoch(aware_eastern) == expected_ms


def test_pre_epoch_returns_negative() -> None:
    pre_epoch = datetime(1969, 1, 1)
    result = datetime_to_epoch(pre_epoch)
    assert result < 0
    # 1969-01-01 is exactly -365 days from epoch
    assert result == -365 * 24 * 3600 * 1000.0

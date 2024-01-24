from ast import Div
import json

FALSE = False

NULL = None

def getjson():
    dict = {
      "data": {
        "platformInfo": {
          "platformSlug": "epic",
          "platformUserId": "65b9945a-13d9-4e53-b08a-48b82d268c84",
          "platformUserHandle": "oFrikk",
          "platformUserIdentifier": "oFrikk",
          "avatarUrl": NULL,
          "additionalParameters": NULL
        },
        "userInfo": {
          "userId": NULL,
          "isPremium": FALSE,
          "isVerified": FALSE,
          "isInfluencer": FALSE,
          "isPartner": FALSE,
          "countryCode": NULL,
          "customAvatarUrl": NULL,
          "customHeroUrl": NULL,
          "customAvatarFrame": NULL,
          "customAvatarFrameInfo": NULL,
          "premiumDuration": NULL,
          "socialAccounts": [],
          "pageviews": 487,
          "xpTier": NULL,
          "isSuspicious": NULL
        },
        "metadata": {
          "lastUpdated": {
            "value": "2023-12-24T22:48:09.8481235+00:00",
            "displayValue": "2023-12-24T22:48:09.8481235+00:00"
          },
          "playerId": 16891578,
          "currentSeason": 27
        },
        "segments": [
          {
            "type": "overview",
            "attributes": {},
            "metadata": {
              "name": "Lifetime"
            },
            "expiryDate": "0001-01-01T00:00:00+00:00",
            "stats": {
              "wins": {
                "rank": 140574,
                "percentile": 96.3,
                "displayName": "Wins",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 7097,
                "displayValue": "7,097",
                "displayType": "Number"
              },
              "goals": {
                "rank": 148284,
                "percentile": 96.2,
                "displayName": "Goals",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 17863,
                "displayValue": "17,863",
                "displayType": "Number"
              },
              "mVPs": {
                "rank": 167249,
                "percentile": 95.7,
                "displayName": "MVPs",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 2988,
                "displayValue": "2,988",
                "displayType": "Number"
              },
              "saves": {
                "rank": 70179,
                "percentile": 98.2,
                "displayName": "Saves",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 18269,
                "displayValue": "18,269",
                "displayType": "Number"
              },
              "assists": {
                "rank": 105958,
                "percentile": 97.2,
                "displayName": "Assists",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 7660,
                "displayValue": "7,660",
                "displayType": "Number"
              },
              "shots": {
                "rank": 81123,
                "percentile": 97.9,
                "displayName": "Shots",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 46299,
                "displayValue": "46,299",
                "displayType": "Number"
              },
              "goalShotRatio": {
                "rank": 8681184,
                "percentile": 0,
                "displayName": "Goal Shot Ratio",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 38.58182682131363,
                "displayValue": "38.6",
                "displayType": "NumberPrecision1"
              },
              "score": {
                "rank": 50351,
                "percentile": 99.3,
                "displayName": "TRN Score",
                "displayCategory": "General",
                "category": "general",
                "description": "Tracker Network Score is a custom formula made to determine skill by considering several factors such as ranked play and goals, mvps, etc.",
                "metadata": {},
                "value": 4472798.732702702,
                "displayValue": "4,472,798.7",
                "displayType": "NumberPrecision1"
              },
              "seasonRewardLevel": {
                "rank": NULL,
                "percentile": 99.1,
                "displayName": "Season Reward Level",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s4-19.png",
                  "rankName": "Grand Champion"
                },
                "value": 7,
                "displayValue": "7",
                "displayType": "Number"
              },
              "seasonRewardWins": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Season Reward Wins",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {},
                "value": 0,
                "displayValue": "0",
                "displayType": "Number"
              },
              "tRNRating": {
                "rank": NULL,
                "percentile": 85,
                "displayName": "TRN Rating",
                "displayCategory": "General",
                "category": "general",
                "description": "Tracker Network Score is a custom formula made to determine skill by considering several factors such as ranked play and goals, mvps, etc.",
                "metadata": {},
                "value": 2815.742017897484,
                "displayValue": "2,815.7",
                "displayType": "NumberPrecision1"
              }
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "playlistId": 0,
              "season": 27
            },
            "metadata": {
              "name": "Un-Ranked"
            },
            "expiryDate": "0001-01-01T00:00:00+00:00",
            "stats": {
              "tier": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s4-0.png",
                  "name": "Unranked"
                },
                "value": 0,
                "displayValue": "0",
                "displayType": "Number"
              },
              "division": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "name": "Division I"
                },
                "value": 0,
                "displayValue": "0",
                "displayType": "Number"
              },
              "matchesPlayed": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Matches",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 0,
                "displayValue": "0",
                "displayType": "Number"
              },
              "winStreak": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "WinStreak",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {
                  "type": "win"
                },
                "value": 0,
                "displayValue": "0",
                "displayType": "Number"
              },
              "rating": {
                "rank": 5548,
                "percentile": 99.7,
                "displayName": "Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s4-0.png",
                  "tierName": "Unranked"
                },
                "value": 1752,
                "displayValue": "1,752",
                "displayType": "Number"
              },
              "peakRating": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Peak Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {},
                "value": NULL,
                "displayValue": NULL,
                "displayType": "Number"
              }
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "playlistId": 10,
              "season": 27
            },
            "metadata": {
              "name": "Ranked Duel 1v1"
            },
            "expiryDate": "0001-01-01T00:00:00+00:00",
            "stats": {
              "tier": {
                "rank": NULL,
                "percentile": 99.4,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s15rank19.png",
                  "name": "Grand Champion I"
                },
                "value": 19,
                "displayValue": "19",
                "displayType": "Number"
              },
              "division": {
                "rank": NULL,
                "percentile": 47,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "deltaDown": 5,
                  "deltaUp": 14,
                  "name": "Division III"
                },
                "value": 2,
                "displayValue": "2",
                "displayType": "Number"
              },
              "matchesPlayed": {
                "rank": NULL,
                "percentile": 98.8,
                "displayName": "Matches",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 39,
                "displayValue": "39",
                "displayType": "Number"
              },
              "winStreak": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "WinStreak",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {
                  "type": "loss"
                },
                "value": 2,
                "displayValue": "-2",
                "displayType": "Number"
              },
              "rating": {
                "rank": 6404,
                "percentile": 99.6,
                "displayName": "Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s15rank19.png",
                  "tierName": "Grand Champion I"
                },
                "value": 1203,
                "displayValue": "1,203",
                "displayType": "Number"
              },
              "peakRating": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Peak Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s15rank19.png",
                  "tierName": "Grand Champion I"
                },
                "value": 1212,
                "displayValue": "1,212",
                "displayType": "Number"
              }
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "playlistId": 11,
              "season": 27
            },
            "metadata": {
              "name": "Ranked Doubles 2v2"
            },
            "expiryDate": "0001-01-01T00:00:00+00:00",
            "stats": {
              "tier": {
                "rank": NULL,
                "percentile": 99.5,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s15rank20.png",
                  "name": "Grand Champion II"
                },
                "value": 20,
                "displayValue": "20",
                "displayType": "Number"
              },
              "division": {
                "rank": NULL,
                "percentile": 50,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "deltaDown": 27,
                  "deltaUp": 12,
                  "name": "Division III"
                },
                "value": 2,
                "displayValue": "2",
                "displayType": "Number"
              },
              "matchesPlayed": {
                "rank": NULL,
                "percentile": 98.5,
                "displayName": "Matches",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 140,
                "displayValue": "140",
                "displayType": "Number"
              },
              "winStreak": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "WinStreak",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {
                  "type": "win"
                },
                "value": 1,
                "displayValue": "1",
                "displayType": "Number"
              },
              "rating": {
                "rank": 3214,
                "percentile": 99.8,
                "displayName": "Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s15rank20.png",
                  "tierName": "Grand Champion II"
                },
                "value": 1665,
                "displayValue": "1,665",
                "displayType": "Number"
              },
              "peakRating": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Peak Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s15rank20.png",
                  "tierName": "Grand Champion II"
                },
                "value": 1665,
                "displayValue": "1,665",
                "displayType": "Number"
              }
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "playlistId": 13,
              "season": 27
            },
            "metadata": {
              "name": "Ranked Standard 3v3"
            },
            "expiryDate": "0001-01-01T00:00:00+00:00",
            "stats": {
              "tier": {
                "rank": NULL,
                "percentile": 99.5,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s15rank20.png",
                  "name": "Grand Champion II"
                },
                "value": 20,
                "displayValue": "20",
                "displayType": "Number"
              },
              "division": {
                "rank": NULL,
                "percentile": 47,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "deltaDown": 25,
                  "name": "Division III"
                },
                "value": 2,
                "displayValue": "2",
                "displayType": "Number"
              },
              "matchesPlayed": {
                "rank": NULL,
                "percentile": 99.6,
                "displayName": "Matches",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 142,
                "displayValue": "142",
                "displayType": "Number"
              },
              "winStreak": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "WinStreak",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {
                  "type": "loss"
                },
                "value": 1,
                "displayValue": "-1",
                "displayType": "Number"
              },
              "rating": {
                "rank": 6807,
                "percentile": 99.9,
                "displayName": "Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s15rank20.png",
                  "tierName": "Grand Champion II"
                },
                "value": 1671,
                "displayValue": "1,671",
                "displayType": "Number"
              },
              "peakRating": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Peak Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s15rank20.png",
                  "tierName": "Grand Champion II"
                },
                "value": 1671,
                "displayValue": "1,671",
                "displayType": "Number"
              }
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "playlistId": 27,
              "season": 27
            },
            "metadata": {
              "name": "Hoops"
            },
            "expiryDate": "0001-01-01T00:00:00+00:00",
            "stats": {
              "tier": {
                "rank": NULL,
                "percentile": 97.5,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s4-16.png",
                  "name": "Champion I"
                },
                "value": 16,
                "displayValue": "16",
                "displayType": "Number"
              },
              "division": {
                "rank": NULL,
                "percentile": 28,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "deltaDown": 3,
                  "deltaUp": 10,
                  "name": "Division II"
                },
                "value": 1,
                "displayValue": "1",
                "displayType": "Number"
              },
              "matchesPlayed": {
                "rank": NULL,
                "percentile": 88,
                "displayName": "Matches",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 1,
                "displayValue": "1",
                "displayType": "Number"
              },
              "winStreak": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "WinStreak",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {
                  "type": "loss"
                },
                "value": 1,
                "displayValue": "-1",
                "displayType": "Number"
              },
              "rating": {
                "rank": 42451,
                "percentile": 97.6,
                "displayName": "Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s4-16.png",
                  "tierName": "Champion I"
                },
                "value": 938,
                "displayValue": "938",
                "displayType": "Number"
              },
              "peakRating": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Peak Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s4-16.png",
                  "tierName": "Champion I"
                },
                "value": 938,
                "displayValue": "938",
                "displayType": "Number"
              }
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "playlistId": 28,
              "season": 27
            },
            "metadata": {
              "name": "Rumble"
            },
            "expiryDate": "0001-01-01T00:00:00+00:00",
            "stats": {
              "tier": {
                "rank": NULL,
                "percentile": 97.8,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s4-17.png",
                  "name": "Champion II"
                },
                "value": 17,
                "displayValue": "17",
                "displayType": "Number"
              },
              "division": {
                "rank": NULL,
                "percentile": 76,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "deltaDown": 7,
                  "deltaUp": 10,
                  "name": "Division IV"
                },
                "value": 3,
                "displayValue": "3",
                "displayType": "Number"
              },
              "matchesPlayed": {
                "rank": NULL,
                "percentile": 95.8,
                "displayName": "Matches",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 7,
                "displayValue": "7",
                "displayType": "Number"
              },
              "winStreak": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "WinStreak",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {
                  "type": "loss"
                },
                "value": 1,
                "displayValue": "-1",
                "displayType": "Number"
              },
              "rating": {
                "rank": 23808,
                "percentile": 98.6,
                "displayName": "Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s4-17.png",
                  "tierName": "Champion II"
                },
                "value": 1104,
                "displayValue": "1,104",
                "displayType": "Number"
              },
              "peakRating": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Peak Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s4-17.png",
                  "tierName": "Champion II"
                },
                "value": 1104,
                "displayValue": "1,104",
                "displayType": "Number"
              }
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "playlistId": 29,
              "season": 27
            },
            "metadata": {
              "name": "Dropshot"
            },
            "expiryDate": "0001-01-01T00:00:00+00:00",
            "stats": {
              "tier": {
                "rank": NULL,
                "percentile": 98.8,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s4-18.png",
                  "name": "Champion III"
                },
                "value": 18,
                "displayValue": "18",
                "displayType": "Number"
              },
              "division": {
                "rank": NULL,
                "percentile": 77,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "deltaDown": 11,
                  "deltaUp": 6,
                  "name": "Division IV"
                },
                "value": 3,
                "displayValue": "3",
                "displayType": "Number"
              },
              "matchesPlayed": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Matches",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 0,
                "displayValue": "0",
                "displayType": "Number"
              },
              "winStreak": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "WinStreak",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {
                  "type": "loss"
                },
                "value": 1,
                "displayValue": "-1",
                "displayType": "Number"
              },
              "rating": {
                "rank": 10253,
                "percentile": 99.3,
                "displayName": "Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s4-18.png",
                  "tierName": "Champion III"
                },
                "value": 1048,
                "displayValue": "1,048",
                "displayType": "Number"
              },
              "peakRating": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Peak Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {},
                "value": NULL,
                "displayValue": NULL,
                "displayType": "Number"
              }
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "playlistId": 30,
              "season": 27
            },
            "metadata": {
              "name": "Snowday"
            },
            "expiryDate": "0001-01-01T00:00:00+00:00",
            "stats": {
              "tier": {
                "rank": NULL,
                "percentile": 77,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s4-11.png",
                  "name": "Platinum II"
                },
                "value": 11,
                "displayValue": "11",
                "displayType": "Number"
              },
              "division": {
                "rank": NULL,
                "percentile": 43,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "deltaDown": 7,
                  "deltaUp": 12,
                  "name": "Division II"
                },
                "value": 1,
                "displayValue": "1",
                "displayType": "Number"
              },
              "matchesPlayed": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Matches",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 0,
                "displayValue": "0",
                "displayType": "Number"
              },
              "winStreak": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "WinStreak",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {
                  "type": "loss"
                },
                "value": 8,
                "displayValue": "-8",
                "displayType": "Number"
              },
              "rating": {
                "rank": 547193,
                "percentile": 69,
                "displayName": "Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s4-11.png",
                  "tierName": "Platinum II"
                },
                "value": 686,
                "displayValue": "686",
                "displayType": "Number"
              },
              "peakRating": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Peak Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {},
                "value": NULL,
                "displayValue": NULL,
                "displayType": "Number"
              }
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "playlistId": 34,
              "season": 27
            },
            "metadata": {
              "name": "Tournament Matches"
            },
            "expiryDate": "0001-01-01T00:00:00+00:00",
            "stats": {
              "tier": {
                "rank": NULL,
                "percentile": 99.3,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s15rank20.png",
                  "name": "Grand Champion II"
                },
                "value": 20,
                "displayValue": "20",
                "displayType": "Number"
              },
              "division": {
                "rank": NULL,
                "percentile": 27,
                "displayName": "Matches",
                "displayCategory": "General",
                "category": "general",
                "description": NULL,
                "metadata": {
                  "deltaDown": 14,
                  "deltaUp": 23,
                  "name": "Division II"
                },
                "value": 1,
                "displayValue": "1",
                "displayType": "Number"
              },
              "matchesPlayed": {
                "rank": NULL,
                "percentile": 61,
                "displayName": "Matches",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {},
                "value": 5,
                "displayValue": "5",
                "displayType": "Number"
              },
              "winStreak": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "WinStreak",
                "displayCategory": "Performance",
                "category": "performance",
                "description": NULL,
                "metadata": {
                  "type": "loss"
                },
                "value": 1,
                "displayValue": "-1",
                "displayType": "Number"
              },
              "rating": {
                "rank": 2851,
                "percentile": 99.6,
                "displayName": "Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s15rank20.png",
                  "tierName": "Grand Champion II"
                },
                "value": 1615,
                "displayValue": "1,615",
                "displayType": "Number"
              },
              "peakRating": {
                "rank": NULL,
                "percentile": NULL,
                "displayName": "Peak Rating",
                "displayCategory": "Skill",
                "category": "skill",
                "description": NULL,
                "metadata": {
                  "iconUrl": "https://trackercdn.com/cdn/tracker.gg/rocket-league/ranks/s15rank20.png",
                  "tierName": "Grand Champion II"
                },
                "value": 1627,
                "displayValue": "1,627",
                "displayType": "Number"
              }
            }
          }
        ],
        "availableSegments": [
          {
            "type": "playlist",
            "attributes": {
              "season": 1
            },
            "metadata": {
              "name": "1"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 2
            },
            "metadata": {
              "name": "2"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 3
            },
            "metadata": {
              "name": "3"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 4
            },
            "metadata": {
              "name": "4"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 5
            },
            "metadata": {
              "name": "5"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 6
            },
            "metadata": {
              "name": "6"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 7
            },
            "metadata": {
              "name": "7"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 8
            },
            "metadata": {
              "name": "8"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 9
            },
            "metadata": {
              "name": "9"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 10
            },
            "metadata": {
              "name": "10"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 11
            },
            "metadata": {
              "name": "11"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 12
            },
            "metadata": {
              "name": "12"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 13
            },
            "metadata": {
              "name": "13"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 14
            },
            "metadata": {
              "name": "14"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 15
            },
            "metadata": {
              "name": "Season 1 (15)"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 16
            },
            "metadata": {
              "name": "Season 2 (16)"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 17
            },
            "metadata": {
              "name": "Season 3 (17)"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 18
            },
            "metadata": {
              "name": "Season 4 (18)"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 19
            },
            "metadata": {
              "name": "Season 5 (19)"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 20
            },
            "metadata": {
              "name": "Season 6 (20)"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 21
            },
            "metadata": {
              "name": "Season 7 (21)"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 22
            },
            "metadata": {
              "name": "Season 8 (22)"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 23
            },
            "metadata": {
              "name": "Season 9 (23)"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 24
            },
            "metadata": {
              "name": "Season 10 (24)"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 25
            },
            "metadata": {
              "name": "Season 11 (25)"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 26
            },
            "metadata": {
              "name": "Season 12 (26)"
            }
          },
          {
            "type": "playlist",
            "attributes": {
              "season": 27
            },
            "metadata": {
              "name": "Season 13 (27)"
            }
          }
        ],
        "expiryDate": "2023-12-24T22:52:09.913135+00:00"
      }
    }
    return dict

def get_playlist(data):
    return data["metadata"]["name"]  # Gives playlist name -> All ranked playlists

def get_rank(data):
    return data["stats"]["tier"]["metadata"]["name"]  # Gives rank name

def get_division(data):
    return data["stats"]["division"]["metadata"]["name"]  # Gives division name

def get_mmr(data):
    return data["stats"]["rating"]["value"]  # Gives MMR value

def rank_number(rank):
    if rank == "Supersonic Legend":
        return 230
    elif rank == "Grand Champion III":
        return 220
    elif rank == "Grand Champion II":
        return 210
    elif rank == "Grand Champion I":
        return 200
    elif rank == "Champion III":
        return 190
    elif rank == "Champion II":
        return 180
    elif rank == "Champion I":
        return 170
    elif rank == "Diamond III":
        return 160
    elif rank == "Diamond II":
        return 150
    elif rank == "Diamond I":
        return 140
    elif rank == "Platinum III":
        return 13
    elif rank == "Platinum II":
        return 120
    elif rank == "Platinum I":
        return 110
    elif rank == "Gold III":
        return 100
    elif rank == "Gold II":
        return 90
    elif rank == "Gold I":
        return 80
    elif rank == "Silver III":
        return 70
    elif rank == "Silver II":
        return 60
    elif rank == "Silver I":
        return 50
    elif rank == "Bronze III":
        return 40
    elif rank == "Bronze II":
        return 30
    elif rank == "Bronze I":
        return 20
    elif rank == "Unranked":
        return 10
    else:
        return 0
    
def rank_num_with_division(rank, division):
    new_rank_num = rank_number(rank)
    if division == "Division I":
        return new_rank_num+1
    elif division == "Division II":
        return new_rank_num+2
    elif division == "Division III":
        return new_rank_num+3
    else:
        return new_rank_num
    
    
def get_highest_rank(data):
    highest_rank = 0
    for each in data["data"]["segments"][1:9]:
        num = rank_num_with_division(rank=get_rank(each), division=get_division(each))
        if (highest_rank < num):
            highest_rank = num
    return highest_rank

def get_name(data):
    return""

def get_location(ID):
    if ID == 0:
        return 100, 10
    elif ID == 1:
        return 200, 10
    elif ID == 2:
        return 300, 10
    elif ID == 3:
        return 300, 320
    elif ID == 4:
        return 300, 630
    elif ID == 5:
        return 400, 10
    elif ID == 6:
        return 400, 320
    elif ID == 7:
        return 400, 630
    elif ID == 8:
        return 500, 10
    else:
        return 0,0

# dict = getjson()
# for data in dict["data"]["segments"][1:9]:
#     print(f"{data['metadata']['name']:>25}: ({data['stats']['rating']['value']}) {data['stats']['tier']['metadata']['name']} {data['stats']['division']['metadata']['name']}")



# Imports PIL module
from PIL import Image, ImageDraw, ImageFont
import PIL

data = getjson()
# MAKE 1000,600
im = Image.new(mode="RGB", size=(1920, 1080),color=(0,0,0)) #creates the base

I1 = ImageDraw.Draw(im) # allows text to be added

myFont = ImageFont.truetype('Roboto-Black.ttf', 19) #different font sizes
myFont2 = ImageFont.truetype('Roboto-Black.ttf', 25)
myFont3 = ImageFont.truetype('Roboto-Black.ttf', 15)

myFont5 = ImageFont.truetype('Roboto-Black.ttf', 40)
myFont6 = ImageFont.truetype('Roboto-Black.ttf', 30)

myFont8 = ImageFont.truetype('Roboto-Black.ttf', 50)
    
down_count = 10 #x value the loop starts creating pics
across_count = 10
count = 0

highest_rank = get_highest_rank(data)
first = 1

I1.text((30, 10), (data["data"]["platformInfo"]["platformSlug"]).capitalize(), font=myFont, fill = (255, 255, 255)) #adds text
    
for data in data["data"]["segments"][1:11]:
    rank = get_rank(data)
    division = get_division(data)
    if rank_num_with_division(rank, division) == highest_rank and first == 1: #checks if its the highest rank
        im2 = Image.open(r"icons\{}.webp".format(rank)).convert("RGBA") #gets icon
        im2 = im2.resize((240,240), PIL.Image.LANCZOS)
        im.paste(im2, (300, 80), mask = im2) #adds icon
        I1.text((520, 140), "Highest Rank:", font=myFont3, fill = (255, 255, 255)) #adds text
        I1.text((520, 155), get_playlist(data), font=myFont6, fill = (255, 255, 255))
        I1.text((520, 180), str(get_mmr(data)), font=myFont5, fill = (213, 182, 10))
        I1.text((520, 220), rank + " " + division, font=myFont, fill = (255, 255, 255))
        first = 0
    else:
        down_count, across_count = get_location(count) #changes location based on iteration

        im2 = Image.open(r"icons\{}.webp".format(rank)).convert("RGBA") #gets icon
        im2 = im2.resize((100,100), PIL.Image.LANCZOS)
        im.paste(im2, (across_count, down_count), mask = im2) #adds icon
        I1.text((across_count+100, down_count+25), get_playlist(data), font=myFont, fill = (255, 255, 255)) #adds text
        I1.text((across_count+100, down_count+42), str(get_mmr(data)), font=myFont2, fill = (213, 182, 10))
        I1.text((across_count+100, down_count+67), rank + " " + division, font=myFont3, fill = (255, 255, 255))
        count+=1

im.show() #shows the image (optional)

